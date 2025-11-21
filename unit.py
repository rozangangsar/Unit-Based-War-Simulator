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
        
        if ENABLE_MORALE:
            self.morale = DEFAULT_MORALE
        else:
            self.morale = 100 # Nilai placeholder, tidak akan berpengaruh jika moral nonaktif
        
        self.name = name 

        # Orientasi: 0=Utara, 1=Timur, 2=Selatan, 3=Barat
        self.orientation = 0 # Default Utara
        if self.faction == "Roma": # Umumnya Roma mulai di selatan menghadap utara pada peta umum
            self.orientation = 0 
        else: # Carthage umumnya mulai di utara menghadap selatan
            self.orientation = 2 

        self.is_destroyed = False
        self.is_fleeing = False # Akan selalu False jika moral nonaktif atau tidak terpicu
        self.target = None # Unit musuh yang menjadi target

        # Warna berdasarkan faksi dan tipe
        if self.faction == "Roma":
            self.base_color = RED
        else:
            self.base_color = BLUE
        
        if self.unit_type == "Archer":
            self.color = GREEN if self.faction == "Roma" else (50, 150, 255) 
        elif self.unit_type == "Cavalry":
            self.color = YELLOW if self.faction == "Roma" else (180, 0, 180) 
        elif self.unit_type == "Spearman":
            self.color = ORANGE if self.faction == "Roma" else (100, 100, 255)
        else:
            self.color = self.base_color
            
        self._apply_type_specific_attributes()

    def _apply_type_specific_attributes(self):
        if self.unit_type == "Archer":
            self.attack_range = max(self.attack_range, 5) # Pastikan jangkauan pemanah cukup jauh
            self.defense = max(1, self.defense - 2) # Pemanah biasanya lebih rentan
            self.hp = int(self.max_hp * 0.8) # Pemanah mungkin HP lebih kecil
            self.max_hp = self.hp
        elif self.unit_type == "Cavalry":
            self.speed = max(self.speed, 2) # Kavaleri lebih cepat
            self.attack_power += 2
        elif self.unit_type == "Spearman":
            self.defense +=1 # Penombak punya pertahanan lebih baik

    def draw(self, screen):
        if not self.is_destroyed:
            rect = pygame.Rect(self.x * GRID_SIZE, self.y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(screen, self.color, rect)
            
            # Indikator orientasi
            center_x = self.x * GRID_SIZE + GRID_SIZE // 2
            center_y = self.y * GRID_SIZE + GRID_SIZE // 2
            line_length = GRID_SIZE // 2
            
            if self.orientation == 0: # Utara
                end_point = (center_x, center_y - line_length)
            elif self.orientation == 1: # Timur
                end_point = (center_x + line_length, center_y)
            elif self.orientation == 2: # Selatan
                end_point = (center_x, center_y + line_length)
            elif self.orientation == 3: # Barat
                end_point = (center_x - line_length, center_y)
            else: # Default jika orientasi tidak valid
                end_point = (center_x, center_y - line_length)
            pygame.draw.line(screen, BLACK, (center_x, center_y), end_point, 2)

    def get_grid_pos(self):
        return (self.x, self.y)

    def distance_to(self, other_unit_or_pos):
        if isinstance(other_unit_or_pos, Unit):
            other_x, other_y = other_unit_or_pos.x, other_unit_or_pos.y
        else: 
            other_x, other_y = other_unit_or_pos
        return math.sqrt((self.x - other_x)**2 + (self.y - other_y)**2)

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

    def _is_cell_occupied(self, pos, all_units, self_unit):
        for unit in all_units:
            if unit != self_unit and not unit.is_destroyed and unit.get_grid_pos() == pos:
                return True
        return False

    def move_towards(self, target_pos_tuple, all_units):
        # Hanya bergerak jika tidak hancur
        if self.is_destroyed:
            return

        # Tentukan apakah unit sedang kabur (hanya jika moral aktif)
        is_actually_fleeing = ENABLE_MORALE and self.is_fleeing

        # Tentukan arah delta x dan y
        if is_actually_fleeing:
            # Bergerak menjauh dari target (yang diasumsikan musuh terdekat)
            dx = self.x - target_pos_tuple[0]
            dy = self.y - target_pos_tuple[1]
        else:
            # Bergerak menuju target
            dx = target_pos_tuple[0] - self.x
            dy = target_pos_tuple[1] - self.y

        # Coba bergerak di sumbu yang perbedaannya lebih besar dulu
        # Atau acak jika sama (untuk menghindari gerakan monoton)
        
        moved_this_step = False
        new_pos_x, new_pos_y = self.x, self.y

        # Logika pergerakan yang lebih memilih sumbu dengan delta terbesar
        if abs(dx) > abs(dy): # Lebih prioritas gerakan horizontal
            if dx != 0:
                potential_x = self.x + (1 if dx > 0 else -1)
                if 0 <= potential_x < MAP_WIDTH and not self._is_cell_occupied((potential_x, self.y), all_units, self):
                    new_pos_x = potential_x
                    moved_this_step = True
            if not moved_this_step and dy != 0: # Jika tidak bisa horizontal, coba vertikal
                potential_y = self.y + (1 if dy > 0 else -1)
                if 0 <= potential_y < MAP_HEIGHT and not self._is_cell_occupied((self.x, potential_y), all_units, self):
                    new_pos_y = potential_y
                    moved_this_step = True
        else: # Lebih prioritas gerakan vertikal atau sama
            if dy != 0:
                potential_y = self.y + (1 if dy > 0 else -1)
                if 0 <= potential_y < MAP_HEIGHT and not self._is_cell_occupied((self.x, potential_y), all_units, self):
                    new_pos_y = potential_y
                    moved_this_step = True
            if not moved_this_step and dx != 0: # Jika tidak bisa vertikal, coba horizontal
                potential_x = self.x + (1 if dx > 0 else -1)
                if 0 <= potential_x < MAP_WIDTH and not self._is_cell_occupied((potential_x, self.y), all_units, self):
                    new_pos_x = potential_x
                    moved_this_step = True
        
        if moved_this_step:
            # Update orientasi jika tidak sedang kabur
            if not is_actually_fleeing:
                if new_pos_x > self.x: self.orientation = 1 # Timur
                elif new_pos_x < self.x: self.orientation = 3 # Barat
                elif new_pos_y > self.y: self.orientation = 2 # Selatan
                elif new_pos_y < self.y: self.orientation = 0 # Utara
            
            self.x, self.y = new_pos_x, new_pos_y

    def take_damage(self, damage_amount, attacker_pos=None, all_units=None):
        self.hp -= damage_amount
        # print(f"{self.faction} {self.unit_type} at ({self.x},{self.y}) takes {damage_amount} damage. HP: {self.hp}/{self.max_hp}")
        
        if self.hp <= 0:
            self.hp = 0
            self.is_destroyed = True
            print(f"{self.faction} {self.unit_type} {self.name} at ({self.x},{self.y}) has been destroyed!")
            if ENABLE_MORALE and all_units:
                self.notify_allies_of_fall(all_units)
            return

        if ENABLE_MORALE:
            hp_percentage = self.hp / self.max_hp
            if hp_percentage < 0.2:
                self.update_morale("hp_critical", amount=MORALE_HP_20_PERCENT_PENALTY)
            elif hp_percentage < 0.5:
                self.update_morale("hp_low", amount=MORALE_HP_50_PERCENT_PENALTY)

    def notify_allies_of_fall(self, all_units):
        if not ENABLE_MORALE: 
            return
        for unit in all_units:
            if not unit.is_destroyed and unit.faction == self.faction and unit != self:
                if self.distance_to(unit) <= MORALE_ALLY_FALLEN_RADIUS:
                    unit.update_morale("ally_fallen", amount=MORALE_ALLY_FALLEN_PENALTY)
                    
    def get_relative_position_of_attacker(self, attacker):
        dx = attacker.x - self.x
        dy = attacker.y - self.y

        # Toleransi untuk menentukan "lebih besar" agar diagonal tidak selalu flank
        tolerance = 0.5 

        if self.orientation == 0: # Menghadap Utara (atas, -Y)
            if dy < 0 and abs(dy) > abs(dx) - tolerance: return "front"
            if dy > 0 and abs(dy) > abs(dx) - tolerance: return "rear"
            if dx != 0: return "flank"
        elif self.orientation == 1: # Menghadap Timur (kanan, +X)
            if dx > 0 and abs(dx) > abs(dy) - tolerance: return "front"
            if dx < 0 and abs(dx) > abs(dy) - tolerance: return "rear"
            if dy != 0: return "flank"
        elif self.orientation == 2: # Menghadap Selatan (bawah, +Y)
            if dy > 0 and abs(dy) > abs(dx) - tolerance: return "front"
            if dy < 0 and abs(dy) > abs(dx) - tolerance: return "rear"
            if dx != 0: return "flank"
        elif self.orientation == 3: # Menghadap Barat (kiri, -X)
            if dx < 0 and abs(dx) > abs(dy) - tolerance: return "front"
            if dx > 0 and abs(dx) > abs(dy) - tolerance: return "rear"
            if dy != 0: return "flank"
        return "front" 

    def attack(self, target_unit, all_units):
        if self.is_destroyed or target_unit.is_destroyed:
            return
        if ENABLE_MORALE and self.is_fleeing:
            return

        dist_to_target = self.distance_to(target_unit)
        if dist_to_target > self.attack_range:
            return

        # print(f"{self.faction} {self.unit_type} at ({self.x},{self.y}) attacks {target_unit.faction} {target_unit.unit_type} at ({target_unit.x},{target_unit.y})")

        if random.random() > HIT_CHANCE:
            # print("Attack missed!")
            return

        current_attack_power = self.attack_power
        if ENABLE_MORALE and self.morale < MORALE_LOW_THRESHOLD:
            current_attack_power *= (1 - MORALE_LOW_EFFECT_PENALTY)

        damage_multiplier = 1.0
        attacker_relative_pos = target_unit.get_relative_position_of_attacker(self)
        
        if attacker_relative_pos == "flank":
            damage_multiplier = FLANK_BONUS
            # print("Flanking bonus!")
        elif attacker_relative_pos == "rear":
            damage_multiplier = REAR_ATTACK_BONUS
            # print("Rear attack bonus!")

        if self.unit_type == "Cavalry" and target_unit.unit_type == "Archer":
            current_attack_power *= 1.20 # Bonus 20%
            # print("Cavalry bonus vs Archer!")

        if self.unit_type == "Archer" and target_unit.unit_type == "Spearman" and attacker_relative_pos == "front":
            damage_multiplier *= 0.70 # Malus 30%
            # print("Archer penalty vs Spearman (front)!")
            
        current_defense = target_unit.defense
        if ENABLE_MORALE and target_unit.morale < MORALE_LOW_THRESHOLD:
            current_defense *= (1 - MORALE_LOW_EFFECT_PENALTY)
            
        if target_unit.unit_type == "Spearman" and self.unit_type == "Cavalry" and attacker_relative_pos == "front":
            current_defense *= 1.25 # Bonus pertahanan 25%
            # print("Spearman defense bonus vs Cavalry (front)!")

        damage = (current_attack_power * damage_multiplier) - current_defense
        damage = max(1, int(damage))

        target_unit.take_damage(damage, attacker_pos=(self.x, self.y), all_units=all_units)

    def update_morale(self, event_type=None, amount=0, all_units=None):
        if not ENABLE_MORALE:
            self.is_fleeing = False
            return

        initial_morale = self.morale
        
        if event_type == "ally_fallen":
            self.morale += amount
        elif event_type == "hp_low" or event_type == "hp_critical":
            self.morale += amount
        
        if all_units: 
            enemies_around = 0
            enemy_faction = "Carthage" if self.faction == "Roma" else "Roma"
            relevant_enemies = [u for u in all_units if u.faction == enemy_faction and not u.is_destroyed]
            
            for enemy in relevant_enemies:
                if self.distance_to(enemy) <= MORALE_SURROUNDED_RADIUS:
                    enemies_around +=1
            
            if enemies_around >= MORALE_SURROUNDED_THRESHOLD:
                self.morale += MORALE_SURROUNDED_PENALTY
                # print(f"{self.name} feels surrounded! Morale penalty.")

        self.morale = max(0, min(100, self.morale))

        if self.morale < initial_morale:
            pass
            # print(f"{self.faction} {self.unit_type} at ({self.x},{self.y}) morale changed to {self.morale} (was {initial_morale}) due to {event_type if event_type else 'check'}.")

        if self.morale < MORALE_LOW_THRESHOLD and self.morale > MORALE_ROUT_THRESHOLD:
            if random.random() < MORALE_FLEE_CHANCE:
                if not self.is_fleeing : print(f"{self.faction} {self.unit_type} {self.name} at ({self.x},{self.y}) is fleeing due to low morale ({self.morale})!")
                self.is_fleeing = True
        elif self.morale <= MORALE_ROUT_THRESHOLD:
            if not self.is_fleeing : print(f"{self.faction} {self.unit_type} {self.name} at ({self.x},{self.y}) is routing (morale at zero)!")
            self.is_fleeing = True 
        
        if self.is_fleeing and self.morale >= MORALE_LOW_THRESHOLD:
            # print(f"{self.faction} {self.unit_type} {self.name} at ({self.x},{self.y}) is no longer fleeing.")
            self.is_fleeing = False

    def update(self, all_units, enemy_units):
        if self.is_destroyed:
            return

        if ENABLE_MORALE:
            self.update_morale(all_units=all_units) 

        current_speed = self.speed
        # Jika moral rendah dan aktif, kurangi kecepatan juga (opsional)
        # if ENABLE_MORALE and self.morale < MORALE_LOW_THRESHOLD:
        #     current_speed = max(1, int(self.speed * (1 - MORALE_LOW_EFFECT_PENALTY)))


        for _ in range(current_speed): # Unit bergerak/bertindak sebanyak kecepatannya
            if self.is_destroyed: # Periksa lagi jika unit hancur di tengah loop speed
                break

            # Logika kabur
            if ENABLE_MORALE and self.is_fleeing:
                nearest_enemy_to_flee_from = self.find_nearest_enemy(enemy_units)
                if nearest_enemy_to_flee_from:
                    self.move_towards(nearest_enemy_to_flee_from.get_grid_pos(), all_units)
                continue # Jika kabur, tidak melakukan aksi lain di sub-langkah ini

            # Cari target jika belum ada atau target sebelumnya hancur
            if self.target is None or self.target.is_destroyed:
                self.target = self.find_nearest_enemy(enemy_units)

            if self.target:
                if self.distance_to(self.target) <= self.attack_range:
                    self.attack(self.target, all_units)
                    # Setelah menyerang, unit mungkin tidak bergerak lagi di giliran ini,
                    # atau bisa juga bergerak setelah menyerang jika ada sisa 'speed'.
                    # Untuk saat ini, menyerang mengakhiri sub-langkah dari loop speed.
                    break 
                else:
                    self.move_towards(self.target.get_grid_pos(), all_units)
                    # Jika setelah bergerak jadi dalam jangkauan, bisa langsung serang
                    if self.target and not self.target.is_destroyed and self.distance_to(self.target) <= self.attack_range:
                        self.attack(self.target, all_units)
                        break 
            else:
                # Tidak ada target, mungkin diam atau patroli (tidak diimplementasikan)
                break # Keluar dari loop speed jika tidak ada target