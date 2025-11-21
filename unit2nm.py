# unit.py
import pygame
import random
import math
from config import * # Impor semua konstanta dari config.py

class Unit:
    def __init__(self, x, y, unit_type, faction, hp, attack_power, defense, attack_range, speed, name="Unit"):
        self.x = x  # Posisi grid X
        self.y = y  # Posisi grid Y
        self.unit_type = unit_type # "Archer", "Cavalry", "Spearman"
        self.faction = faction     # "Roma" atau "Carthage"
        
        self.max_hp = hp
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.attack_range = attack_range
        self.speed = speed
        self.morale = DEFAULT_MORALE
        self.name = name # Bisa digunakan untuk debugging atau info tambahan

        # Orientasi: 0=Utara, 1=Timur, 2=Selatan, 3=Barat (bisa diubah)
        # Untuk awal, kita bisa asumsikan Roma menghadap Selatan (2), Kartago Utara (0)
        self.orientation = 0 # Default Utara
        if self.faction == "Roma":
            self.orientation = 2 # Menghadap ke bawah (Selatan)
        else: # Carthage
            self.orientation = 0 # Menghadap ke atas (Utara)

        self.is_destroyed = False
        self.is_fleeing = False
        self.target = None # Unit musuh yang menjadi target

        # Warna berdasarkan faksi dan tipe (bisa diperluas)
        if self.faction == "Roma":
            self.color = RED
        else:
            self.color = BLUE
        
        if self.unit_type == "Archer":
            self.color = GREEN if self.faction == "Roma" else (50, 50, 255) # Biru muda untuk pemanah Kartago
        elif self.unit_type == "Cavalry":
            self.color = YELLOW if self.faction == "Roma" else (150, 0, 150) # Ungu untuk kavaleri Kartago
        elif self.unit_type == "Spearman":
            self.color = ORANGE if self.faction == "Roma" else (100, 100, 200) # Biru keabuan untuk penombak Kartago
            
        # Atribut khusus berdasarkan tipe unit
        self._apply_type_specific_attributes()

    def _apply_type_specific_attributes(self):
        # Di sini kita bisa menyesuaikan atribut lebih lanjut
        # Contoh: Pemanah punya jangkauan lebih jauh, Kavaleri lebih cepat
        if self.unit_type == "Archer":
            self.attack_range = 5 # Jangkauan pemanah lebih jauh
            # Mungkin HP atau defense lebih rendah
            self.defense = max(1, self.defense - 2)
        elif self.unit_type == "Cavalry":
            self.speed = 2 # Kavaleri lebih cepat
            # Mungkin serangan lebih tinggi
            self.attack_power += 2
        # Spearman mungkin punya defense lebih tinggi sebagai default

    def draw(self, screen):
        if not self.is_destroyed:
            rect = pygame.Rect(self.x * GRID_SIZE, self.y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(screen, self.color, rect)
            
            # Tambahkan indikator orientasi (misalnya, garis kecil)
            center_x = self.x * GRID_SIZE + GRID_SIZE // 2
            center_y = self.y * GRID_SIZE + GRID_SIZE // 2
            if self.orientation == 0: # Utara
                end_y = self.y * GRID_SIZE
                pygame.draw.line(screen, BLACK, (center_x, center_y), (center_x, end_y), 2)
            elif self.orientation == 1: # Timur
                end_x = (self.x + 1) * GRID_SIZE
                pygame.draw.line(screen, BLACK, (center_x, center_y), (end_x, center_y), 2)
            elif self.orientation == 2: # Selatan
                end_y = (self.y + 1) * GRID_SIZE
                pygame.draw.line(screen, BLACK, (center_x, center_y), (center_x, end_y), 2)
            elif self.orientation == 3: # Barat
                end_x = self.x * GRID_SIZE
                pygame.draw.line(screen, BLACK, (center_x, center_y), (end_x, center_y), 2)

    def get_grid_pos(self):
        return (self.x, self.y)

    def distance_to(self, other_unit_or_pos):
        if isinstance(other_unit_or_pos, Unit):
            other_x, other_y = other_unit_or_pos.x, other_unit_or_pos.y
        else: # Asumsi tuple (x, y)
            other_x, other_y = other_unit_or_pos
        # Jarak Manhattan untuk grid, atau Euclidean jika diperlukan
        # return abs(self.x - other_x) + abs(self.y - other_y) # Manhattan
        return math.sqrt((self.x - other_x)**2 + (self.y - other_y)**2) # Euclidean

    def find_nearest_enemy(self, enemy_list):
        closest_enemy = None
        min_dist = float('inf')
        for enemy in enemy_list:
            if not enemy.is_destroyed:
                dist = self.distance_to(enemy)
                if dist < min_dist:
                    min_dist = dist
                    closest_enemy = enemy
        return closest_enemy

    def move_towards(self, target_pos, all_units):
        # Logika pergerakan sederhana: bergerak selangkah demi selangkah
        # Bisa diperumit dengan pathfinding A* nanti jika perlu
        # Untuk saat ini, kita coba gerakan langsung yang paling mendekati
        
        # Pergerakan berdasarkan orientasi juga bisa jadi pilihan, tapi ini lebih fleksibel
        # Kita akan coba bergerak di X atau Y yang mengurangi jarak paling banyak

        if self.is_fleeing: # Jika kabur, bergerak menjauh
            # Bergerak menjauh dari musuh terdekat (perlu diimplementasikan)
            # Untuk sekarang, jika kabur, kita anggap dia tidak bergerak mendekat
            # Bisa juga bergerak ke arah acak yang menjauh
            # Misal, jika target_pos adalah musuh, kita balik arahnya
            dx_flee = self.x - target_pos[0]
            dy_flee = self.y - target_pos[1]
        else: # Bergerak menuju target
            dx_flee = target_pos[0] - self.x
            dy_flee = target_pos[1] - self.y

        potential_moves = []

        # Coba bergerak horizontal
        if dx_flee != 0:
            new_x_h = self.x + (1 if dx_flee > 0 else -1)
            if 0 <= new_x_h < MAP_WIDTH and not self._is_cell_occupied((new_x_h, self.y), all_units, self):
                potential_moves.append(((new_x_h, self.y), self.distance_to(target_pos)))
        
        # Coba bergerak vertikal
        if dy_flee != 0:
            new_y_v = self.y + (1 if dy_flee > 0 else -1)
            if 0 <= new_y_v < MAP_HEIGHT and not self._is_cell_occupied((self.x, new_y_v), all_units, self):
                potential_moves.append(((self.x, new_y_v), self.distance_to(target_pos)))
        
        # Jika ada gerakan diagonal yang mungkin (jika speed > 1 atau aturan memperbolehkan)
        # Untuk speed = 1, kita batasi ke ortogonal dulu
        # Jika ingin diagonal:
        # if dx_flee != 0 and dy_flee != 0:
        # new_x_d = self.x + (1 if dx_flee > 0 else -1)
        # new_y_d = self.y + (1 if dy_flee > 0 else -1)
        # if 0 <= new_x_d < MAP_WIDTH and 0 <= new_y_d < MAP_HEIGHT and \
        # not self._is_cell_occupied((new_x_d, new_y_d), all_units, self):
        # potential_moves.append(((new_x_d, new_y_d), self.distance_to(target_pos)))
        
        if not potential_moves:
            return # Tidak bisa bergerak

        # Pilih gerakan terbaik (yang paling mengurangi jarak ke target jika mendekat, atau menambah jika kabur)
        if self.is_fleeing:
            potential_moves.sort(key=lambda item: item[1], reverse=True) # Jarak terjauh
        else:
            potential_moves.sort(key=lambda item: item[1]) # Jarak terdekat
            
        best_move_pos, _ = potential_moves[0]
        
        # Update orientasi berdasarkan arah gerakan
        if best_move_pos[0] > self.x: self.orientation = 1 # Timur
        elif best_move_pos[0] < self.x: self.orientation = 3 # Barat
        elif best_move_pos[1] > self.y: self.orientation = 2 # Selatan
        elif best_move_pos[1] < self.y: self.orientation = 0 # Utara

        self.x, self.y = best_move_pos

    def _is_cell_occupied(self, pos, all_units, self_unit):
        for unit in all_units:
            if unit != self_unit and not unit.is_destroyed and unit.get_grid_pos() == pos:
                return True
        return False

    def take_damage(self, damage_amount, attacker_pos=None, all_units=None):
        self.hp -= damage_amount
        print(f"{self.faction} {self.unit_type} at ({self.x},{self.y}) takes {damage_amount} damage. HP: {self.hp}/{self.max_hp}")
        
        if self.hp <= 0:
            self.hp = 0
            self.is_destroyed = True
            print(f"{self.faction} {self.unit_type} at ({self.x},{self.y}) has been destroyed!")
            # Beritahu unit kawan sekitar bahwa ada yang gugur (untuk morale)
            if all_units:
                self.notify_allies_of_fall(all_units)
            return

        # Cek pemicu moral karena HP rendah
        if self.hp < self.max_hp * 0.2:
            self.update_morale("hp_critical", amount=MORALE_HP_20_PERCENT_PENALTY)
        elif self.hp < self.max_hp * 0.5:
            self.update_morale("hp_low", amount=MORALE_HP_50_PERCENT_PENALTY)

    def notify_allies_of_fall(self, all_units):
        for unit in all_units:
            if not unit.is_destroyed and unit.faction == self.faction and unit != self:
                if self.distance_to(unit) <= MORALE_ALLY_FALLEN_RADIUS:
                    unit.update_morale("ally_fallen", amount=MORALE_ALLY_FALLEN_PENALTY)
                    
    def get_relative_position_of_attacker(self, attacker):
        # Fungsi ini menentukan apakah penyerang ada di depan, samping, atau belakang
        # Berdasarkan orientasi target (self)
        
        # Vektor dari target ke penyerang
        dx = attacker.x - self.x
        dy = attacker.y - self.y

        if self.orientation == 0: # Menghadap Utara (atas, -Y)
            if dy < 0 and abs(dy) > abs(dx): return "front"
            if dy > 0 and abs(dy) > abs(dx): return "rear"
            if dx != 0: return "flank"
        elif self.orientation == 1: # Menghadap Timur (kanan, +X)
            if dx > 0 and abs(dx) > abs(dy): return "front"
            if dx < 0 and abs(dx) > abs(dy): return "rear"
            if dy != 0: return "flank"
        elif self.orientation == 2: # Menghadap Selatan (bawah, +Y)
            if dy > 0 and abs(dy) > abs(dx): return "front"
            if dy < 0 and abs(dy) > abs(dx): return "rear"
            if dx != 0: return "flank"
        elif self.orientation == 3: # Menghadap Barat (kiri, -X)
            if dx < 0 and abs(dx) > abs(dy): return "front"
            if dx > 0 and abs(dx) > abs(dy): return "rear"
            if dy != 0: return "flank"
        return "front" # Default jika tidak jelas (misal, diagonal tepat)

    def attack(self, target_unit, all_units):
        if self.is_destroyed or target_unit.is_destroyed or self.is_fleeing:
            return

        # 1. Cek Jangkauan
        dist_to_target = self.distance_to(target_unit)
        if dist_to_target > self.attack_range:
            # print(f"{self.name} cannot attack {target_unit.name}. Target out of range ({dist_to_target} > {self.attack_range})")
            return

        print(f"{self.faction} {self.unit_type} at ({self.x},{self.y}) attacks {target_unit.faction} {target_unit.unit_type} at ({target_unit.x},{target_unit.y})")

        # 2. Peluang Kena
        if random.random() > HIT_CHANCE:
            print("Attack missed!")
            return

        # 3. Hitung Kekuatan Serangan Dasar
        current_attack_power = self.attack_power
        
        # Penalti moral rendah
        if self.morale < MORALE_LOW_THRESHOLD:
            current_attack_power *= (1 - MORALE_LOW_EFFECT_PENALTY)

        # 4. Bonus Taktis (Flanking & Serangan Belakang)
        attacker_relative_pos = target_unit.get_relative_position_of_attacker(self)
        damage_multiplier = 1.0
        
        if attacker_relative_pos == "flank":
            damage_multiplier = FLANK_BONUS
            print("Flanking bonus!")
        elif attacker_relative_pos == "rear":
            damage_multiplier = REAR_ATTACK_BONUS
            print("Rear attack bonus!")

        # 5. Interaksi Jenis Unit
        # Kavaleri vs. Pemanah: Kavaleri mendapatkan bonus serangan +20% terhadap pemanah jika berhasil mendekat.
        if self.unit_type == "Cavalry" and target_unit.unit_type == "Archer":
            # Kita anggap "berhasil mendekat" adalah jika dalam jangkauan serangan kavaleri
            # yang biasanya melee range (1 atau 2)
            if dist_to_target <= self.attack_range: # Seharusnya ini selalu true jika sampai sini
                current_attack_power *= 1.20
                print("Cavalry bonus vs Archer!")

        # Pemanah vs. Unit Berperisai (dari depan): Serangan pemanah terhadap unit berperisai dari depan menghasilkan kerusakan -30%
        if self.unit_type == "Archer" and target_unit.unit_type == "Spearman" and attacker_relative_pos == "front":
            damage_multiplier *= 0.70 # Atau bisa juga current_attack_power *= 0.70
            print("Archer penalty vs Spearman (front)!")
            
        # 6. Hitung Pertahanan Target
        current_defense = target_unit.defense
        # Penalti moral rendah pada pertahanan target
        if target_unit.morale < MORALE_LOW_THRESHOLD:
            current_defense *= (1 - MORALE_LOW_EFFECT_PENALTY)
            
        # Penombak (perisai) vs. Kavaleri (dari depan): Penombak mendapatkan bonus pertahanan +25%
        if target_unit.unit_type == "Spearman" and self.unit_type == "Cavalry" and attacker_relative_pos == "front":
            current_defense *= 1.25
            print("Spearman defense bonus vs Cavalry (front)!")

        # 7. Perhitungan Kerusakan
        damage = (current_attack_power * damage_multiplier) - current_defense
        damage = max(1, int(damage)) # Kerusakan minimal 1

        # 8. Terapkan Kerusakan
        target_unit.take_damage(damage, attacker_pos=(self.x, self.y), all_units=all_units)

    def update_morale(self, event_type=None, amount=0, all_units=None):
        # Pemicu Penurunan Moral
        initial_morale = self.morale
        
        if event_type == "ally_fallen":
            self.morale += amount # amount sudah negatif dari config
        elif event_type == "hp_low" or event_type == "hp_critical":
            # Cek agar tidak berulang kali kena penalti untuk status HP yang sama
            # Ini bisa di-handle dengan state atau memastikan event hanya trigger sekali
            # Untuk sekarang, kita biarkan sederhana; take_damage yang memanggil ini
            self.morale += amount
        
        # Cek terkepung (dilakukan setiap giliran atau saat update)
        if all_units: # Hanya jika daftar semua unit tersedia
            enemies_around = 0
            # Tentukan daftar musuh
            enemy_faction = "Carthage" if self.faction == "Roma" else "Roma"
            relevant_enemies = [u for u in all_units if u.faction == enemy_faction and not u.is_destroyed]
            
            for enemy in relevant_enemies:
                if self.distance_to(enemy) <= MORALE_SURROUNDED_RADIUS:
                    enemies_around +=1
            
            if enemies_around >= MORALE_SURROUNDED_THRESHOLD:
                # Penalti ini bisa diberikan sekali atau setiap giliran selama terkepung
                # Untuk sekarang, kita berikan setiap kali kondisi terpenuhi saat update_morale dipanggil dengan all_units
                self.morale += MORALE_SURROUNDED_PENALTY
                print(f"{self.name} feels surrounded! Morale penalty.")

        self.morale = max(0, min(100, self.morale)) # Batasi moral antara 0-100

        if self.morale < initial_morale:
            print(f"{self.faction} {self.unit_type} at ({self.x},{self.y}) morale changed to {self.morale} (was {initial_morale}) due to {event_type if event_type else 'check'}.")

        # Efek Moral Rendah
        if self.morale < MORALE_LOW_THRESHOLD and self.morale > MORALE_ROUT_THRESHOLD:
            # Penalti sudah dihitung di attack/defense
            # Peluang Mundur/Kabur
            if random.random() < MORALE_FLEE_CHANCE:
                self.is_fleeing = True
                print(f"{self.name} is fleeing due to low morale!")
        elif self.morale <= MORALE_ROUT_THRESHOLD:
            self.is_fleeing = True # Otomatis kabur jika moral 0
            print(f"{self.name} is routing (morale at zero)!")
        
        # Jika moral pulih di atas ambang batas kabur, unit berhenti kabur
        if self.is_fleeing and self.morale >= MORALE_LOW_THRESHOLD:
            self.is_fleeing = False
            print(f"{self.name} is no longer fleeing.")

    def update(self, all_units, enemy_units):
        if self.is_destroyed:
            return

        # 1. Update moral secara umum (misal, cek terkepung)
        self.update_morale(all_units=all_units) # Ini akan cek kondisi terkepung

        # 2. Jika kabur, bergerak menjauh
        if self.is_fleeing:
            nearest_enemy = self.find_nearest_enemy(enemy_units)
            if nearest_enemy:
                # Bergerak menjauh dari musuh terdekat
                # target_pos untuk move_towards akan menjadi musuh, tapi fungsi move_towards akan membalik arah jika is_fleeing
                for _ in range(self.speed): # Bergerak sebanyak speed
                    self.move_towards(nearest_enemy.get_grid_pos(), all_units)
            return # Tidak melakukan apa-apa lagi jika kabur

        # 3. Cari Target
        if self.target is None or self.target.is_destroyed:
            self.target = self.find_nearest_enemy(enemy_units)

        if self.target:
            # 4. Jika target dalam jangkauan, serang. Jika tidak, bergerak mendekat.
            if self.distance_to(self.target) <= self.attack_range:
                self.attack(self.target, all_units)
            else:
                # Bergerak sebanyak 'speed' langkah
                for _ in range(self.speed):
                     # Periksa lagi apakah target masih valid setelah setiap langkah kecil (jika speed > 1)
                    if self.target and not self.target.is_destroyed:
                        self.move_towards(self.target.get_grid_pos(), all_units)
                        # Jika setelah bergerak, target jadi dalam jangkauan, bisa langsung serang di iterasi ini
                        if self.distance_to(self.target) <= self.attack_range:
                            self.attack(self.target, all_units)
                            break # Keluar dari loop pergerakan karena sudah menyerang
                    else: # Target gugur atau tidak ada lagi
                        self.target = None # Cari target baru di iterasi berikutnya
                        break
        else:
            # Tidak ada target, mungkin bisa implementasikan logika "hold formation" atau patroli
            # Untuk saat ini, diam jika tidak ada target
            # print(f"{self.name} has no target.")
            pass