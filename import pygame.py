import pygame
import random

# ==========================================
# 1. 게임 초기화 및 기본 설정
# ==========================================
pygame.init() # Pygame 라이브러리 사용을 위한 필수 초기화

# 화면 크기 설정 (가로 480, 세로 640)
screen_width = 480
screen_height = 640
screen = pygame.display.set_mode((screen_width, screen_height))

# 상단 타이틀 바 설정
pygame.display.set_caption("Quiz: Avoid the Poop (Pygame Project)")

# 초당 프레임 수(FPS) 조절을 위한 Clock 객체 생성
clock = pygame.time.Clock()

# ==========================================
# 2. 게임 요소 설정 (캐릭터, 장애물, 배경)
# ==========================================

# 배경화면 생성 (흰색)
background = pygame.Surface((screen_width, screen_height))
background.fill((255, 255, 255)) 

# 플레이어 캐릭터 설정
character = pygame.Surface((30, 30))
character.fill((0, 0, 255)) # 파란색 사각형으로 캐릭터 표현
character_size = character.get_rect().size
character_width = character_size[0]
character_height = character_size[1]

# 캐릭터 시작 위치 (화면 하단 중앙)
character_x_pos = (screen_width / 2) - (character_width / 2)
character_y_pos = screen_height - character_height

# 이동 좌표 및 속도 설정
to_x = 0
character_speed = 0.6

# 장애물(똥) 설정
enemy = pygame.Surface((30, 30))
enemy.fill((255, 0, 0)) # 빨간색 사각형으로 장애물 표현
enemy_size = enemy.get_rect().size
enemy_width = enemy_size[0]
enemy_height = enemy_size[1]

# 장애물 시작 위치 (X축은 랜덤, Y축은 화면 맨 위)
enemy_x_pos = random.randint(0, screen_width - enemy_width)
enemy_y_pos = 0
enemy_speed = 10 # 낙하 속도

# ==========================================
# 3. 메인 게임 루프 (이벤트 처리, 위치 업데이트, 충돌 감지)
# ==========================================
running = True # 게임 진행 여부 플래그
while running:
    dt = clock.tick(30) # 게임 화면의 초당 프레임 수(FPS)를 30으로 고정

    # --- 이벤트 처리 ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT: # 창 닫기 버튼을 누르면 게임 종료
            running = False
        
        if event.type == pygame.KEYDOWN: # 키보드가 눌렸을 때 이동 방향 결정
            if event.key == pygame.K_LEFT:
                to_x -= character_speed
            elif event.key == pygame.K_RIGHT:
                to_x += character_speed
        
        if event.type == pygame.KEYUP: # 키보드에서 손을 떼면 이동 멈춤
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                to_x = 0

    # --- 위치 업데이트 ---
    # 캐릭터 위치 계산 (프레임 보정값 dt를 곱해 부드러운 이동 구현)
    character_x_pos += to_x * dt

    # 캐릭터 화면 밖 이탈 방지 (경계 처리)
    if character_x_pos < 0:
        character_x_pos = 0
    elif character_x_pos > screen_width - character_width:
        character_x_pos = screen_width - character_width

    # 장애물 낙하 로직
    enemy_y_pos += enemy_speed

    # 장애물이 바닥에 닿으면 다시 위에서 생성 (X 위치는 랜덤 재생성)
    if enemy_y_pos > screen_height:
        enemy_y_pos = 0
        enemy_x_pos = random.randint(0, screen_width - enemy_width)

    # --- 충돌 감지 ---
    # 충돌 체크를 위해 캐릭터와 장애물의 현재 좌표(Rect) 업데이트
    character_rect = character.get_rect()
    character_rect.left = character_x_pos
    character_rect.top = character_y_pos

    enemy_rect = enemy.get_rect()
    enemy_rect.left = enemy_x_pos
    enemy_rect.top = enemy_y_pos

    # colliderect 함수로 캐릭터와 장애물의 겹침(충돌) 확인
    if character_rect.colliderect(enemy_rect):
        print("Collision Detected! Game Over.")
        running = False

    # --- 화면 출력 ---
    screen.blit(background, (0, 0)) # 배경 그리기
    screen.blit(character, (character_x_pos, character_y_pos)) # 캐릭터 그리기
    screen.blit(enemy, (enemy_x_pos, enemy_y_pos)) # 장애물 그리기

    pygame.display.update() # 매 프레임마다 변경 사항을 화면에 반영

# 게임 종료 처리
pygame.quit()