# config.py

#pengaturan sistem moral
ENABLE_MORALE = True
TEAM_MORALE_COLLAPSE_THRESHOLD = 31 # Jika rata-rata moral tim < 20, tim kalah

# Ukuran Layar
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800
GRID_SIZE = 20  # Ukuran setiap sel di grid
MAP_WIDTH = SCREEN_WIDTH // GRID_SIZE
MAP_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Warna
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)      # Roma
BLUE = (0, 0, 200)     # Kartago (atau Ungu)
GREEN = (0, 200, 0)    # Pemanah
YELLOW = (200, 200, 0) # Kavaleri
ORANGE = (200, 100, 0) # Penombak
GREY = (128, 128, 128) # Grid lines

# Atribut Umum Unit (Contoh Awal - bisa disesuaikan per jenis unit)
DEFAULT_HP = 100
DEFAULT_ATTACK_POWER = 10
DEFAULT_DEFENSE = 5
DEFAULT_RANGE = 1  # Untuk unit melee, jarak 1 sel
DEFAULT_SPEED = 1  # Bergerak 1 sel per iterasi
DEFAULT_MORALE = 100

# Peluang
HIT_CHANCE = 0.80 # 80%

# Bonus Taktis
FLANK_BONUS = 1.25
REAR_ATTACK_BONUS = 1.5

# Moral
MORALE_ALLY_FALLEN_RADIUS = 5 # Radius untuk melihat kawan gugur
MORALE_ALLY_FALLEN_PENALTY = -2
MORALE_HP_50_PERCENT_PENALTY = -10
MORALE_HP_20_PERCENT_PENALTY = -15
MORALE_SURROUNDED_THRESHOLD = 3 # Jumlah musuh minimal untuk dianggap terkepung
MORALE_SURROUNDED_RADIUS = 2    # Radius dekat untuk pengepungan
MORALE_SURROUNDED_PENALTY = -20
MORALE_LOW_THRESHOLD = 30
MORALE_LOW_EFFECT_PENALTY = 0.20 # Pengurangan 20%
MORALE_FLEE_CHANCE = 0.15
MORALE_ROUT_THRESHOLD = 0

# Frame per second (kecepatan simulasi)
FPS = 5 # Kita bisa atur lebih cepat atau lambat nanti