import random

def create_teams(names, team_size=3):
    # 1. 원본 리스트를 복사한 뒤 무작위로 섞기
    shuffled_names = names.copy()
    random.shuffle(shuffled_names)
    
    # 2. 결과 저장용 리스트
    teams = []
    
    # 3. 지정된 인원수(3명)씩 잘라서 조 편성
    for i in range(0, len(shuffled_names), team_size):
        team = shuffled_names[i:i + team_size]
        teams.append(team)
    
    return teams

# --- 사용 예시 ---
# 참여자 명단 (원하는 이름을 넣으세요)
members = [
    "강하영", "구본준", "김경진", "김민혁", 
    "김성민", "김창권", "도현학", "문희재", 
    "박재민", "박종호", "박창현", "박현수", 
    "백승범", "신다훈", "유재혁", "이강현", 
    "이민형", "이성민", "장시영", 
    "조영리", "조형민", "최다솔", "추수아", 
    "추인규", "홍진원", "황주성"
]

# 함수 실행
result_teams = create_teams(members)

# 결과 출력
print("🎉 조 편성 결과 🎉")
print("-" * 20)
for idx, team in enumerate(result_teams, 1):
    print(f"{idx}조: {', '.join(team)}")