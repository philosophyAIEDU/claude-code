"""
기본 사용 예제 - 개별 Agent 사용법
"""

import sys
sys.path.append('..')

from agents import (
    CurriculumDesigner,
    ContentWriter,
    AssessmentCreator,
    PedagogyAdvisor,
    ResearchAssistant
)


def example_curriculum_designer():
    """커리큘럼 디자이너 사용 예제"""
    print("\n" + "="*60)
    print("📋 커리큘럼 디자이너 예제")
    print("="*60 + "\n")

    designer = CurriculumDesigner()

    # 커리큘럼 설계
    result = designer.process_request(
        "파이썬 프로그래밍 초급 과정",
        context={
            "target_audience": "프로그래밍 입문자",
            "duration": "8주",
            "level": "beginner"
        }
    )

    print(result)

    # 코스 개요 생성
    outline = designer.design_course_outline(
        topic="파이썬 프로그래밍",
        weeks=8,
        level="beginner"
    )

    print("\n생성된 코스 개요:")
    print(f"- 주제: {outline['topic']}")
    print(f"- 기간: {outline['duration_weeks']}주")
    print(f"- 수준: {outline['level']}")


def example_content_writer():
    """콘텐츠 라이터 사용 예제"""
    print("\n" + "="*60)
    print("✍️  콘텐츠 라이터 예제")
    print("="*60 + "\n")

    writer = ContentWriter()

    # 강의 노트 작성
    lecture_notes = writer.write_lecture_notes(
        "변수와 데이터 타입",
        detail_level="medium"
    )

    print(lecture_notes)

    # 튜토리얼 작성
    tutorial = writer.write_tutorial(
        "첫 번째 파이썬 프로그램 작성하기",
        steps=["환경 설정", "코드 작성", "실행 및 디버깅"]
    )

    print("\n" + tutorial)


def example_assessment_creator():
    """평가 제작자 사용 예제"""
    print("\n" + "="*60)
    print("📝 평가 제작자 예제")
    print("="*60 + "\n")

    creator = AssessmentCreator()

    # 퀴즈 생성
    quiz = creator.create_quiz(
        topic="파이썬 기초",
        num_questions=5,
        question_types=["multiple_choice", "short_answer"],
        difficulty="easy"
    )

    print(f"퀴즈 생성 완료:")
    print(f"- 주제: {quiz['topic']}")
    print(f"- 문제 수: {quiz['num_questions']}")
    print(f"- 난이도: {quiz['difficulty']}")

    # 루브릭 생성
    rubric = creator.create_rubric(
        assignment_name="파이썬 미니 프로젝트",
        criteria=["기능 구현", "코드 품질", "문서화", "창의성"],
        max_score=100
    )

    print(f"\n루브릭 생성 완료:")
    print(f"- 과제명: {rubric['assignment']}")
    print(f"- 총점: {rubric['max_score']}")
    print(f"- 평가 기준 수: {len(rubric['criteria'])}")


def example_pedagogy_advisor():
    """교수법 어드바이저 사용 예제"""
    print("\n" + "="*60)
    print("💡 교수법 어드바이저 예제")
    print("="*60 + "\n")

    advisor = PedagogyAdvisor()

    # 교수법 제안
    advice = advisor.suggest_teaching_method(
        topic="데이터 구조",
        learning_objectives=[
            "데이터 구조의 개념 이해",
            "적절한 자료구조 선택 능력",
            "실제 문제에 적용"
        ],
        constraints={
            "duration": 180,  # 분
            "class_size": 30,
            "environment": "온라인"
        }
    )

    print(advice)

    # 수업 계획안 생성
    lesson_plan = advisor.create_lesson_plan(
        topic="리스트와 딕셔너리",
        duration=90,
        objectives=["리스트 조작", "딕셔너리 활용"]
    )

    print(f"\n수업 계획안 생성:")
    print(f"- 주제: {lesson_plan['topic']}")
    print(f"- 총 시간: {lesson_plan['duration_minutes']}분")


def example_research_assistant():
    """연구 어시스턴트 사용 예제"""
    print("\n" + "="*60)
    print("🔍 연구 어시스턴트 예제")
    print("="*60 + "\n")

    researcher = ResearchAssistant()

    # 문헌 검토
    review = researcher.conduct_literature_review(
        topic="프로그래밍 교육",
        keywords=["코딩 교육", "컴퓨팅 사고", "교육 효과"],
        time_period="최근 5년"
    )

    print(f"문헌 검토 완료:")
    print(f"- 주제: {review['topic']}")
    print(f"- 키워드: {', '.join(review['keywords'])}")

    # 학습 자료 수집
    resources = researcher.gather_resources(
        topic="파이썬 프로그래밍",
        resource_types=["articles", "videos", "courses"]
    )

    print(f"\n학습 자료 수집 완료:")
    for resource_type, items in resources.items():
        if isinstance(items, list):
            print(f"- {resource_type}: {len(items)}개")


def main():
    """모든 예제 실행"""
    print("\n" + "="*60)
    print("🎓 교육 자료팀 Agent 기본 사용 예제")
    print("="*60)

    # 각 Agent 예제 실행
    example_curriculum_designer()
    example_content_writer()
    example_assessment_creator()
    example_pedagogy_advisor()
    example_research_assistant()

    print("\n" + "="*60)
    print("✅ 모든 예제 실행 완료!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
