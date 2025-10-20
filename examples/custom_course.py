"""
커스텀 교육 과정 생성 예제
사용자가 직접 주제와 설정을 입력하여 맞춤형 과정을 만드는 예제
"""

import sys
sys.path.append('..')

from agents import TeamCoordinator


def get_user_input():
    """사용자로부터 과정 정보 입력받기"""
    print("\n" + "="*70)
    print("🎯 나만의 교육 과정 생성기")
    print("="*70 + "\n")

    # 주제 입력
    topic = input("📚 과정 주제를 입력하세요: ").strip()
    if not topic:
        topic = "프로그래밍 기초"
        print(f"   → 기본값 사용: {topic}")

    # 기간 입력
    duration_input = input("📅 과정 기간 (주 단위, 기본 4주): ").strip()
    try:
        duration = int(duration_input) if duration_input else 4
    except ValueError:
        duration = 4
        print(f"   → 기본값 사용: {duration}주")

    # 난이도 입력
    print("\n난이도를 선택하세요:")
    print("  1. beginner (초급)")
    print("  2. intermediate (중급)")
    print("  3. advanced (고급)")

    level_input = input("선택 (1-3, 기본 2): ").strip()
    level_map = {
        "1": "beginner",
        "2": "intermediate",
        "3": "advanced"
    }
    level = level_map.get(level_input, "intermediate")
    print(f"   → 선택: {level}")

    # 평가 포함 여부
    include_assessments_input = input("\n📝 평가 자료를 포함하시겠습니까? (y/n, 기본 y): ").strip().lower()
    include_assessments = include_assessments_input != 'n'

    return {
        "topic": topic,
        "duration": duration,
        "level": level,
        "include_assessments": include_assessments
    }


def create_custom_course():
    """사용자 맞춤형 교육 과정 생성"""
    # 사용자 입력 받기
    config = get_user_input()

    print("\n" + "="*70)
    print("⚙️  과정 생성 설정")
    print("="*70)
    print(f"\n주제: {config['topic']}")
    print(f"기간: {config['duration']}주")
    print(f"난이도: {config['level']}")
    print(f"평가 포함: {'예' if config['include_assessments'] else '아니오'}")

    confirm = input("\n위 설정으로 과정을 생성하시겠습니까? (y/n): ").strip().lower()

    if confirm != 'y':
        print("\n❌ 과정 생성이 취소되었습니다.")
        return

    # 팀 코디네이터로 과정 생성
    print("\n" + "="*70)
    print("🚀 과정 생성 시작...")
    print("="*70)

    coordinator = TeamCoordinator()

    course = coordinator.create_complete_course(
        topic=config['topic'],
        duration_weeks=config['duration'],
        level=config['level'],
        include_assessments=config['include_assessments']
    )

    # 결과 저장
    save_results(course, config)

    # 요약 출력
    print_summary(course)


def save_results(course, config):
    """생성된 과정을 파일로 저장"""
    import json
    import os

    # 결과 디렉토리 생성
    results_dir = "course_results"
    os.makedirs(results_dir, exist_ok=True)

    # 파일명 생성 (주제를 파일명으로 사용)
    safe_filename = "".join(c if c.isalnum() or c in (' ', '_') else '_' for c in config['topic'])
    filename = f"{results_dir}/{safe_filename}.json"

    # JSON으로 저장
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(course, f, ensure_ascii=False, indent=2)
        print(f"\n💾 과정이 저장되었습니다: {filename}")
    except Exception as e:
        print(f"\n⚠️  저장 중 오류 발생: {e}")


def print_summary(course):
    """생성된 과정 요약 출력"""
    print("\n" + "="*70)
    print("📊 생성된 교육 과정 요약")
    print("="*70 + "\n")

    print(f"📚 주제: {course['topic']}")
    print(f"📅 기간: {course['duration_weeks']}주")
    print(f"📈 수준: {course['level']}")

    print("\n📦 포함 구성 요소:")
    components = []

    if 'research' in course:
        components.append("✓ 연구 조사 보고서")

    if 'curriculum' in course:
        components.append(f"✓ 커리큘럼 ({course['duration_weeks']}주)")

    if 'pedagogy' in course:
        components.append("✓ 교수법 가이드")

    if 'content' in course:
        components.append(f"✓ 주차별 콘텐츠 ({len(course['content'])}개)")

    if 'assessments' in course:
        assessments = course['assessments']
        quiz_count = sum(1 for key in assessments if 'quiz' in key)
        project_count = sum(1 for key in assessments if 'project' in key)
        components.append(f"✓ 평가 자료 (퀴즈 {quiz_count}개, 프로젝트 {project_count}개)")

    for comp in components:
        print(f"  {comp}")

    print("\n" + "="*70)
    print("🎉 교육 과정 생성 완료!")
    print("="*70 + "\n")

    print("💡 다음 단계:")
    print("  1. 생성된 JSON 파일을 확인하세요")
    print("  2. 각 Agent의 결과물을 검토하세요")
    print("  3. 필요에 따라 내용을 수정하세요")
    print("  4. 실제 교육에 활용하세요")


def main():
    """메인 함수"""
    try:
        create_custom_course()
    except KeyboardInterrupt:
        print("\n\n❌ 사용자에 의해 중단되었습니다.")
    except Exception as e:
        print(f"\n\n⚠️  오류 발생: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
