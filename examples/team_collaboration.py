"""
팀 협업 예제 - TeamCoordinator를 사용한 통합 교육 과정 제작
"""

import sys
sys.path.append('..')

from agents import TeamCoordinator


def create_python_course():
    """파이썬 프로그래밍 과정 생성 예제"""
    print("\n" + "="*70)
    print("🎓 교육 자료팀 협업 예제: 파이썬 프로그래밍 과정")
    print("="*70 + "\n")

    # 팀 코디네이터 초기화
    coordinator = TeamCoordinator()

    # 완전한 교육 과정 생성
    course = coordinator.create_complete_course(
        topic="파이썬 프로그래밍 기초",
        duration_weeks=4,
        level="beginner",
        include_assessments=True
    )

    # 결과 요약
    print("\n" + "="*70)
    print("📊 생성된 교육 과정 요약")
    print("="*70 + "\n")

    print(f"주제: {course['topic']}")
    print(f"기간: {course['duration_weeks']}주")
    print(f"수준: {course['level']}")
    print(f"제작팀: {course['created_by']}")

    print("\n포함 항목:")
    print(f"  ✓ 연구 조사")
    print(f"  ✓ 커리큘럼 ({course['duration_weeks']}주)")
    print(f"  ✓ 교수법 자문")
    print(f"  ✓ 주차별 콘텐츠 ({len(course['content'])}개)")
    print(f"  ✓ 평가 자료 ({len(course.get('assessments', {}))}개)")

    # 보고서 생성
    print("\n" + "="*70)
    print("📄 교육 과정 보고서")
    print("="*70 + "\n")

    report = coordinator.generate_course_report("파이썬 프로그래밍 기초")
    print(report)


def create_data_science_course():
    """데이터 사이언스 과정 생성 예제"""
    print("\n" + "="*70)
    print("🎓 교육 자료팀 협업 예제: 데이터 사이언스 입문")
    print("="*70 + "\n")

    coordinator = TeamCoordinator()

    # 더 긴 과정 생성
    course = coordinator.create_complete_course(
        topic="데이터 사이언스 입문",
        duration_weeks=8,
        level="intermediate",
        include_assessments=True
    )

    print(f"\n✅ '{course['topic']}' 과정 생성 완료!")
    print(f"   - {course['duration_weeks']}주 과정")
    print(f"   - {len(course['content'])}개의 주차별 콘텐츠")
    print(f"   - {len(course.get('assessments', {}))}개의 평가 도구")


def individual_agent_collaboration():
    """개별 Agent 간 협업 예제"""
    print("\n" + "="*70)
    print("🤝 개별 Agent 간 협업 예제")
    print("="*70 + "\n")

    coordinator = TeamCoordinator()

    # 특정 Agent들만 사용한 협업 작업
    task = "효과적인 온라인 코딩 교육 전략"

    results = coordinator.assign_collaborative_task(
        task_description=task,
        agents_needed=[
            "research_assistant",
            "pedagogy_advisor",
            "content_writer"
        ]
    )

    print(f"작업: {task}\n")
    print(f"참여 Agent 수: {len(results)}\n")

    for agent_role, result in results.items():
        print(f"\n{'─'*70}")
        print(f"📋 {agent_role.replace('_', ' ').title()}")
        print(f"{'─'*70}")
        print(result[:500] + "...\n")  # 처음 500자만 출력


def check_team_status():
    """팀 상태 확인 예제"""
    print("\n" + "="*70)
    print("📊 팀 상태 확인")
    print("="*70 + "\n")

    coordinator = TeamCoordinator()

    # 간단한 작업 수행
    coordinator.process_request("파이썬 기초 강의 자료")

    # 팀 상태 조회
    status = coordinator.get_team_status()

    print("코디네이터 상태:")
    print(f"  - 이름: {status['coordinator']['name']}")
    print(f"  - 역할: {status['coordinator']['role']}")
    print(f"  - 히스토리: {status['coordinator']['history_length']}개")

    print("\n팀원 상태:")
    for role, agent_status in status['team_members'].items():
        print(f"\n  {role.replace('_', ' ').title()}:")
        print(f"    - 이름: {agent_status['name']}")
        print(f"    - 전문분야: {len(agent_status['expertise'])}개")


def main():
    """모든 협업 예제 실행"""
    print("\n" + "="*70)
    print("🌟 교육 자료팀 Agent 팀 협업 예제")
    print("="*70)

    # 예제 선택 메뉴
    print("\n실행할 예제를 선택하세요:")
    print("1. 파이썬 프로그래밍 기초 과정 생성")
    print("2. 데이터 사이언스 입문 과정 생성")
    print("3. 개별 Agent 간 협업")
    print("4. 팀 상태 확인")
    print("5. 모든 예제 실행")

    choice = input("\n선택 (1-5): ").strip()

    if choice == "1":
        create_python_course()
    elif choice == "2":
        create_data_science_course()
    elif choice == "3":
        individual_agent_collaboration()
    elif choice == "4":
        check_team_status()
    elif choice == "5":
        create_python_course()
        create_data_science_course()
        individual_agent_collaboration()
        check_team_status()
    else:
        print("\n잘못된 선택입니다. 기본 예제를 실행합니다.")
        create_python_course()

    print("\n" + "="*70)
    print("✅ 예제 실행 완료!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
