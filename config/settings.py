"""
교육 Agent 팀 설정 파일
"""

import os
from typing import Dict, Any
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()


class Settings:
    """전역 설정 클래스"""

    # API 설정
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

    # 기본 모델 설정
    DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4")
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2000"))

    # 교육 설정
    EDUCATION_LEVEL = os.getenv("EDUCATION_LEVEL", "university")
    LANGUAGE = os.getenv("LANGUAGE", "ko")

    # Agent 설정
    AGENT_CONFIG = {
        "curriculum_designer": {
            "name": "커리큘럼 디자이너",
            "max_weeks": 16,
            "min_weeks": 1
        },
        "content_writer": {
            "name": "콘텐츠 라이터",
            "supported_formats": ["markdown", "html", "pdf"],
            "max_length": 10000
        },
        "assessment_creator": {
            "name": "평가 제작자",
            "max_questions": 50,
            "supported_types": [
                "multiple_choice",
                "true_false",
                "short_answer",
                "essay",
                "coding",
                "project"
            ]
        },
        "pedagogy_advisor": {
            "name": "교수법 어드바이저",
            "approaches": [
                "constructivism",
                "collaborative_learning",
                "problem_based_learning",
                "flipped_classroom",
                "project_based_learning",
                "inquiry_based_learning"
            ]
        },
        "research_assistant": {
            "name": "연구 어시스턴트",
            "max_sources": 50,
            "default_time_period": "recent 5 years"
        }
    }

    # 출력 설정
    OUTPUT_DIR = "output"
    SAVE_HISTORY = True
    VERBOSE = True

    @classmethod
    def get_agent_config(cls, agent_type: str) -> Dict[str, Any]:
        """Agent 설정 가져오기"""
        return cls.AGENT_CONFIG.get(agent_type, {})

    @classmethod
    def validate_api_keys(cls) -> bool:
        """API 키 유효성 검사"""
        return bool(cls.OPENAI_API_KEY or cls.ANTHROPIC_API_KEY)

    @classmethod
    def get_all_settings(cls) -> Dict[str, Any]:
        """모든 설정 반환"""
        return {
            "api": {
                "openai_configured": bool(cls.OPENAI_API_KEY),
                "anthropic_configured": bool(cls.ANTHROPIC_API_KEY),
                "default_model": cls.DEFAULT_MODEL
            },
            "model": {
                "temperature": cls.TEMPERATURE,
                "max_tokens": cls.MAX_TOKENS
            },
            "education": {
                "level": cls.EDUCATION_LEVEL,
                "language": cls.LANGUAGE
            },
            "agents": cls.AGENT_CONFIG,
            "output": {
                "directory": cls.OUTPUT_DIR,
                "save_history": cls.SAVE_HISTORY,
                "verbose": cls.VERBOSE
            }
        }


# 전역 설정 인스턴스
settings = Settings()
