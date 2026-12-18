"""
AI-Assisted Terminology Matching Engine for NAMASTE & ICD-11 TM2
================================================================
Implements text normalization, exact matching, multilingual synonym search,
TF-IDF vectorization, cosine similarity, and Explainable AI (XAI) generation.
"""
from typing import Any
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import Config
from database.db import Session
from database.models import TerminologyRecord
from engine.normalizer import (
    clean_text,
    expand_acronyms_and_multilingual,
    tokenize,
    normalize_medical_term
)
from engine.explainability import generate_multilingual_explanation

class TerminologyDTO:
    """Decoupled entity to safely cache terminology records across database sessions."""
    def __init__(
        self, id, term, term_hi, term_mr, namaste_code, icd11_tm2_code,
        icd11_biomed_code, code, system, category, category_hi, category_mr,
        language, description, description_hi, description_mr, synonyms
    ):
        self.id = id
        self.term = term
        self.term_hi = term_hi or term
        self.term_mr = term_mr or term
        self.namaste_code = namaste_code
        self.icd11_tm2_code = icd11_tm2_code
        self.icd11_biomed_code = icd11_biomed_code
        self.code = code or f"{namaste_code or ''} | {icd11_tm2_code or ''}".strip(' |')
        self.system = system
        self.category = category
        self.category_hi = category_hi or category
        self.category_mr = category_mr or category
        self.language = language
        self.description = description
        self.description_hi = description_hi or description
        self.description_mr = description_mr or description
        self.synonyms = synonyms or ""

    def to_dict(self):
        return {
            'id': self.id,
            'term': self.term,
            'term_hi': self.term_hi,
            'term_mr': self.term_mr,
            'namaste_code': self.namaste_code,
            'icd11_tm2_code': self.icd11_tm2_code,
            'icd11_biomed_code': self.icd11_biomed_code,
            'code': self.code,
            'system': self.system,
            'category': self.category,
            'category_hi': self.category_hi,
            'category_mr': self.category_mr,
            'language': self.language,
            'description': self.description,
            'description_hi': self.description_hi,
            'description_mr': self.description_mr,
            'synonyms': [s.strip() for s in self.synonyms.split(';')] if self.synonyms else []
        }

class NAMASTETerminologyMatcher:
    def __init__(self):
        self._corpus_cache = None
        self._term_vectorizer = None
        self._desc_vectorizer = None
        self._term_matrix = None
        self._desc_matrix = None
        self._records: list[TerminologyDTO] = []

    def refresh_cache(self, session: Session = None):
        """Loads terminology records and constructs TF-IDF matrices."""
        close_session = False
        if session is None:
            session = Session()
            close_session = True

        try:
            db_records = session.query(TerminologyRecord).all()
            self._records = [
                TerminologyDTO(
                    id=r.id,
                    term=r.term,
                    term_hi=r.term_hi,
                    term_mr=r.term_mr,
                    namaste_code=r.namaste_code,
                    icd11_tm2_code=r.icd11_tm2_code,
                    icd11_biomed_code=r.icd11_biomed_code,
                    code=r.code,
                    system=r.system,
                    category=r.category,
                    category_hi=r.category_hi,
                    category_mr=r.category_mr,
                    language=r.language,
                    description=r.description,
                    description_hi=r.description_hi,
                    description_mr=r.description_mr,
                    synonyms=r.synonyms
                )
                for r in db_records
            ]

            if not self._records:
                self._term_vectorizer = None
                self._desc_vectorizer = None
                return

            # Build text corpus with English, Hindi, Marathi, and synonyms
            term_corpus = []
            desc_corpus = []

            for r in self._records:
                combined_term_text = (
                    f"{r.term} {r.term_hi} {r.term_mr} {r.synonyms} "
                    f"{r.namaste_code or ''} {r.icd11_tm2_code or ''}"
                )
                term_corpus.append(normalize_medical_term(combined_term_text))

                combined_desc_text = f"{r.description or ''} {r.description_hi or ''} {r.description_mr or ''}"
                desc_corpus.append(normalize_medical_term(combined_desc_text))

            # Fit TF-IDF Vectorizers
            self._term_vectorizer = TfidfVectorizer(
                ngram_range=(1, 3),
                sublinear_tf=True
            )
            self._term_matrix = self._term_vectorizer.fit_transform(term_corpus)

            self._desc_vectorizer = TfidfVectorizer(
                ngram_range=(1, 2),
                sublinear_tf=True
            )
            self._desc_matrix = self._desc_vectorizer.fit_transform(desc_corpus)
            self._corpus_cache = len(self._records)
        finally:
            if close_session:
                session.close()

    def _ensure_cache(self, session: Session):
        current_count = session.query(TerminologyRecord).count()
        if self._corpus_cache != current_count or self._term_matrix is None:
            self.refresh_cache(session)

    def match(
        self,
        source_term: str,
        category: str = None,
        language: str = 'en',
        user_description: str = None,
        session: Session = None
    ) -> dict[str, Any]:
        """
        Executes multilingual matching against NAMASTE & ICD-11 TM2 records.
        """
        if not source_term or not source_term.strip():
            raise ValueError("Medical term cannot be empty.")

        close_session = False
        if session is None:
            session = Session()
            close_session = True

        try:
            self._ensure_cache(session)
            if not self._records:
                return {
                    "original_term": source_term,
                    "mapping_status": "NO_SUITABLE_MATCH",
                    "confidence_score": 0.0,
                    "confidence_percentage": "0.0%",
                    "matching_method": "Database Empty",
                    "best_candidate": None,
                    "alternatives": [],
                    "explanation": generate_multilingual_explanation(
                        source_term, None, [], 0.0, "NO_SUITABLE_MATCH", [], language
                    )
                }

            cleaned_query = clean_text(source_term)
            expanded_query = expand_acronyms_and_multilingual(source_term)
            query_tokens = set(tokenize(source_term))
            norm_query = normalize_medical_term(source_term)

            # Stage 1: Exact Term & Canonical Name Matching (English, Hindi, Marathi)
            for record in self._records:
                rec_terms = [
                    clean_text(record.term),
                    clean_text(record.term_hi),
                    clean_text(record.term_mr)
                ]
                # If exact title or clean title matches
                if cleaned_query in rec_terms or norm_query in [normalize_medical_term(t) for t in rec_terms]:
                    return self._build_result(
                        source_term=source_term,
                        best_record=record,
                        confidence_score=1.0,
                        method="Exact Terminology Match",
                        matched_tokens=list(query_tokens),
                        language=language
                    )

                # Check exact synonyms
                if record.synonyms:
                    syn_list = [clean_text(s.strip()) for s in record.synonyms.split(';') if s.strip()]
                    if cleaned_query in syn_list or any(syn in cleaned_query for syn in syn_list if len(syn) > 3):
                        return self._build_result(
                            source_term=source_term,
                            best_record=record,
                            confidence_score=0.97,
                            method="Multilingual Clinical Synonym Match",
                            matched_tokens=list(query_tokens),
                            language=language
                        )

            # Stage 2: TF-IDF Vector and Cosine Similarity
            query_term_vec = self._term_vectorizer.transform([norm_query])
            term_sims = cosine_similarity(query_term_vec, self._term_matrix).flatten()

            # Description similarity
            query_for_desc = f"{norm_query} {clean_text(user_description or '')}"
            query_desc_vec = self._desc_vectorizer.transform([query_for_desc])
            desc_sims = cosine_similarity(query_desc_vec, self._desc_matrix).flatten()

            candidate_evals = []

            for idx, record in enumerate(self._records):
                sim_term = float(term_sims[idx])
                sim_desc = float(desc_sims[idx])

                # Token Overlap Calculation
                rec_full_text = f"{record.term} {record.term_hi} {record.term_mr} {record.synonyms} {record.description}"
                rec_tokens = set(tokenize(rec_full_text))

                overlap = query_tokens.intersection(rec_tokens)
                coverage = (len(overlap) / len(query_tokens)) if query_tokens else 0.0
                jaccard = (len(overlap) / len(query_tokens.union(rec_tokens))) if (query_tokens and rec_tokens) else 0.0

                # Check synonym phrase containment
                syn_phrase_hit = False
                if record.synonyms:
                    syn_list = [clean_text(s.strip()) for s in record.synonyms.split(';') if s.strip()]
                    for syn in syn_list:
                        if syn and (syn in cleaned_query or cleaned_query in syn or syn in expanded_query):
                            syn_phrase_hit = True
                            break

                # Category Concordance bonus
                cat_bonus = 0.0
                if category and category.lower() != 'all':
                    if record.category.lower() == category.lower():
                        cat_bonus = 0.05

                # Composite score
                token_score = (0.55 * coverage) + (0.45 * jaccard)
                if syn_phrase_hit:
                    token_score = max(token_score, 0.85)

                composite = (0.40 * sim_term) + (0.40 * token_score) + (0.20 * sim_desc) + cat_bonus

                if syn_phrase_hit and (coverage >= 0.5 or sim_term >= 0.4):
                    composite = max(composite, 0.88)
                elif coverage == 1.0 and len(query_tokens) >= 1:
                    composite = max(composite, 0.82)
                elif coverage >= 0.5:
                    composite = max(composite, 0.55)

                composite = max(0.0, min(0.99, composite))

                candidate_evals.append({
                    "record": record,
                    "composite_score": composite,
                    "term_sim": sim_term,
                    "desc_sim": sim_desc,
                    "coverage": coverage,
                    "syn_phrase_hit": syn_phrase_hit,
                    "matched_tokens": list(overlap)
                })

            # Sort descending by composite score
            candidate_evals.sort(key=lambda x: x["composite_score"], reverse=True)

            best = candidate_evals[0]
            best_score = best["composite_score"]

            if best["syn_phrase_hit"]:
                method = "Multilingual Clinical Synonym & Keyword Match"
            elif best["coverage"] >= 0.8:
                method = "TF-IDF Vector Similarity & High Keyword Overlap"
            elif best["desc_sim"] > best["term_sim"]:
                method = "Semantic Clinical Description Matching"
            else:
                method = "TF-IDF Multilingual Cosine Similarity"

            return self._build_result_from_evals(
                source_term=source_term,
                candidate_evals=candidate_evals,
                method=method,
                language=language
            )

        finally:
            if close_session:
                session.close()

    def _build_result_from_evals(
        self,
        source_term: str,
        candidate_evals: list[dict],
        method: str,
        language: str = 'en'
    ) -> dict[str, Any]:
        best = candidate_evals[0]
        best_score = best["composite_score"]
        best_record = best["record"]
        matched_tokens = best["matched_tokens"]

        alternatives = []
        for other in candidate_evals[1:5]:
            rec = other["record"]
            alternatives.append({
                "id": rec.id,
                "term": rec.term,
                "term_hi": rec.term_hi,
                "term_mr": rec.term_mr,
                "namaste_code": rec.namaste_code,
                "icd11_tm2_code": rec.icd11_tm2_code,
                "code": rec.code,
                "category": rec.category,
                "confidence_score": round(other["composite_score"], 4),
                "confidence_percentage": f"{round(other['composite_score'] * 100, 1)}%",
                "matched_tokens": other["matched_tokens"]
            })

        # Calculate margin over top alternative
        margin = 1.0
        if alternatives:
            margin = max(0.0, best_score - alternatives[0]["confidence_score"])

        # Conservative terminology triage thresholds (heuristic, not clinical accuracy).
        # A score is similarity only; it must never be interpreted as diagnostic certainty.
        if best_score < 0.50:
            status = 'NO_SUITABLE_MATCH'
            expert_review_pct = 100.0
            visible_candidate = None
            visible_alternatives = []
        elif best_score >= 0.85 and (margin >= 0.05 or best_score >= 0.97):
            status = 'POSSIBLE_MATCH_FOUND'
            expert_review_pct = round(max(5.0, min(20.0, (1.0 - best_score) * 100)), 1)
            visible_candidate = best_record.to_dict()
            visible_alternatives = alternatives
        else:
            status = 'REQUIRES_EXPERT_REVIEW'
            expert_review_pct = round(max(70.0, min(99.0, (1.0 - margin + 0.3) * 100)), 1)
            visible_candidate = best_record.to_dict()
            visible_alternatives = alternatives

        explanation = generate_multilingual_explanation(
            original_term=source_term,
            best_candidate=visible_candidate,
            alternatives=visible_alternatives,
            confidence_score=best_score,
            status=status,
            matched_tokens=matched_tokens,
            input_language=language
        )

        return {
            "original_term": source_term,
            "mapping_status": status,
            "confidence_score": round(best_score, 4),
            "confidence_percentage": f"{round(best_score * 100, 1)}%",
            "confidence_category": explanation["confidence_category"],
            "expert_review_percentage": f"{expert_review_pct}%",
            "expert_review_pct": expert_review_pct,
            "matching_method": method,
            "best_candidate": visible_candidate,
            "closest_candidate": visible_candidate,
            "alternatives": visible_alternatives,
            "clinical_safety_note": "Terminology mapping only. No diagnosis or medicine recommendation is provided.",
            "explanation": explanation
        }

    def _build_result(
        self,
        source_term: str,
        best_record: TerminologyDTO,
        confidence_score: float,
        method: str,
        matched_tokens: list[str],
        language: str = 'en'
    ) -> dict[str, Any]:
        # Do not fabricate scores for unrelated alternatives on exact matches.
        alternatives = []

        status = 'POSSIBLE_MATCH_FOUND'
        expert_review_pct = round(max(2.0, min(10.0, (1.0 - confidence_score) * 100)), 1)
        explanation = generate_multilingual_explanation(
            original_term=source_term,
            best_candidate=best_record.to_dict(),
            alternatives=alternatives,
            confidence_score=confidence_score,
            status=status,
            matched_tokens=matched_tokens,
            input_language=language
        )

        return {
            "original_term": source_term,
            "mapping_status": status,
            "confidence_score": round(confidence_score, 4),
            "confidence_percentage": f"{round(confidence_score * 100, 1)}%",
            "confidence_category": explanation["confidence_category"],
            "expert_review_percentage": f"{expert_review_pct}%",
            "expert_review_pct": expert_review_pct,
            "matching_method": method,
            "best_candidate": best_record.to_dict(),
            "closest_candidate": best_record.to_dict(),
            "alternatives": alternatives,
            "clinical_safety_note": "Terminology mapping only. No diagnosis or medicine recommendation is provided.",
            "explanation": explanation
        }

# Global matcher engine
matcher_engine = NAMASTETerminologyMatcher()
MedicalTerminologyMatcher = NAMASTETerminologyMatcher
