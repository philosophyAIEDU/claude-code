"""
기본 Agent 클래스 - 모든 교육 Agent의 베이스 클래스
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional, Any
import json


class AgentRole(Enum):
    """Agent 역할 정의"""
    CURRICULUM_DESIGNER = "curriculum_designer"
    CONTENT_WRITER = "content_writer"
    ASSESSMENT_CREATOR = "assessment_creator"
    PEDAGOGY_ADVISOR = "pedagogy_advisor"
    RESEARCH_ASSISTANT = "research_assistant"
    TEAM_COORDINATOR = "team_coordinator"


@dataclass
class AgentMessage:
    """Agent 간 메시지 교환을 위한 데이터 클래스"""
    sender: str
    receiver: str
    content: str
    message_type: str
    metadata: Optional[Dict[str, Any]] = None


class BaseAgent(ABC):
    """
    모든 교육 Agent의 기본 클래스

    각 Agent는 특정 역할과 전문성을 가지며,
    독립적으로 작동하거나 다른 Agent와 협력할 수 있습니다.
    """

    def __init__(
        self,
        name: str,
        role: AgentRole,
        expertise: List[str],
        language: str = "ko",
        model: str = "gpt-4"
    ):
        self.name = name
        self.role = role
        self.expertise = expertise
        self.language = language
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        self.knowledge_base: Dict[str, Any] = {}

    def get_system_prompt(self) -> str:
        """Agent의 시스템 프롬프트 생성"""
        return f"""당신은 {self.name}입니다.
역할: {self.role.value}
전문 분야: {', '.join(self.expertise)}

당신은 교육 자료 제작 팀의 일원으로, 전문적이고 효과적인 교육 콘텐츠를 만드는 데 기여합니다.
항상 {self.language} 언어로 응답하며, 교육학적 원리를 바탕으로 작업합니다."""

    @abstractmethod
    def process_request(self, request: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        요청을 처리하는 메인 메서드
        각 Agent는 이 메서드를 구현해야 합니다.
        """
        pass

    def add_to_history(self, role: str, content: str):
        """대화 히스토리에 메시지 추가"""
        self.conversation_history.append({
            "role": role,
            "content": content
        })

    def clear_history(self):
        """대화 히스토리 초기화"""
        self.conversation_history = []

    def save_knowledge(self, key: str, value: Any):
        """지식 베이스에 정보 저장"""
        self.knowledge_base[key] = value

    def get_knowledge(self, key: str) -> Optional[Any]:
        """지식 베이스에서 정보 조회"""
        return self.knowledge_base.get(key)

    def get_status(self) -> Dict[str, Any]:
        """Agent의 현재 상태 반환"""
        return {
            "name": self.name,
            "role": self.role.value,
            "expertise": self.expertise,
            "language": self.language,
            "history_length": len(self.conversation_history),
            "knowledge_items": len(self.knowledge_base)
        }

    def collaborate(self, other_agent: 'BaseAgent', message: str) -> str:
        """다른 Agent와 협업"""
        agent_message = AgentMessage(
            sender=self.name,
            receiver=other_agent.name,
            content=message,
            message_type="collaboration"
        )

        # 다른 Agent에게 메시지 전달
        response = other_agent.process_request(
            message,
            context={"from_agent": self.name}
        )

        return response

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}', role={self.role.value})"
