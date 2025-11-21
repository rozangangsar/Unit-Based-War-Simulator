# main.py
import pygame
import sys
import random
from config import * # Impor semua konstanta dari config.py
from unit import Unit   # Impor kelas Unit

# --- Helper untuk Penempatan Unit ---
# Set untuk melacak koordinat yang sudah terisi selama setup
placed_coords = set()

def _place_unit_safely(x, y, unit_type, faction, hp, attack_power, defense, attack_range, speed, name, orientation, units_list, current_map_width, current_map_height):
    """
    Mencoba menempatkan unit jika koordinat valid dan belum terisi.
    Mengembalikan True jika berhasil, False jika gagal.
    """
    global placed_coords

    if 0 <= x < current_map_width and 0 <= y < current_map_height:
        if (x, y) not in placed_coords:
            unit = Unit(x, y, unit_type, faction, hp, attack_power, defense, attack_range, speed, name)
            unit.orientation = orientation
            units_list.append(unit)
            placed_coords.add((x, y))
            return True
        else:
            # print(f"Peringatan: Sel ({x},{y}) sudah terisi saat mencoba menempatkan {name}.")
            return False
    else:
        # print(f"Peringatan: Koordinat ({x},{y}) di luar peta ({current_map_width}x{current_map_height}) untuk {name}.")
        return False

# --- Pengaturan Awal Simulasi (Setup) ---
def setup_units_camae_formation(num_roman_spearmen, num_roman_cavalry, num_roman_archers,
                               num_carth_spearmen, num_carth_cavalry, num_carth_archers,
                               map_w, map_h): # Terima map_w dan map_h
    global placed_coords
    placed_coords.clear() 

    roman_units = []
    carthaginian_units = []
    
    center_map_x = map_w // 2
    center_map_y = map_h // 2

    roma_front_y_base = center_map_y + 3  # Disesuaikan agar ada ruang
    carthage_front_y_base = center_map_y - 3

    # --- PENEMPATAN PASUKAN ROMA (MERAH) ---
    # Orientasi Umum Roma: 0 (Menghadap Utara/Ke Atas)
    
    # 1. Velites/Skirmishers Roma (Archers)
    archers_per_line = num_roman_archers // 2
    archer_line_width = archers_per_line 
    archer_start_x = center_map_x - archer_line_width // 2
    
    y_archers1 = roma_front_y_base - 2 
    for i in range(archers_per_line):
        _place_unit_safely(archer_start_x + i, y_archers1, "Archer", "Roma",
                             hp=70, attack_power=8, defense=2, attack_range=5, speed=1, name=f"RA1_{i}", orientation=0, units_list=roman_units, current_map_width=map_w, current_map_height=map_h)
    y_archers2 = roma_front_y_base - 1
    remaining_archers = num_roman_archers - archers_per_line
    for i in range(remaining_archers):
         _place_unit_safely(archer_start_x + i, y_archers2, "Archer", "Roma",
                             hp=70, attack_power=8, defense=2, attack_range=5, speed=1, name=f"RA2_{i}", orientation=0, units_list=roman_units, current_map_width=map_w, current_map_height=map_h)

    # 2. Infanteri Berat Roma (Spearmen)
    inf_roma_width = 10 
    if num_roman_spearmen > 0 :
        inf_roma_depth = (num_roman_spearmen + inf_roma_width -1) // inf_roma_width 
    else:
        inf_roma_depth = 0
        
    inf_roma_start_x = center_map_x - inf_roma_width // 2
    inf_roma_start_y = roma_front_y_base

    count_roman_spearmen = 0
    for d in range(inf_roma_depth):
        for w in range(inf_roma_width):
            if count_roman_spearmen < num_roman_spearmen:
                _place_unit_safely(inf_roma_start_x + w, inf_roma_start_y + d, "Spearman", "Roma",
                                 hp=120, attack_power=12, defense=8, attack_range=1, speed=1, name=f"RS_{count_roman_spearmen}", orientation=0, units_list=roman_units, current_map_width=map_w, current_map_height=map_h)
                count_roman_spearmen +=1

    # 3. Kavaleri Roma (Cavalry)
    cav_roma_left_count = num_roman_cavalry // 2
    cav_roma_right_count = num_roman_cavalry - cav_roma_left_count
    cav_depth = 2 

    if cav_roma_left_count > 0:
        cav_left_width = (cav_roma_left_count + cav_depth -1) // cav_depth
        cav_roma_left_start_x = inf_roma_start_x - cav_left_width -1 
        cav_roma_left_start_y = roma_front_y_base 
        
        count_cav_left = 0
        for d_cav_l in range(cav_depth): # Ganti nama variabel loop
            for w_cav_l in range(cav_left_width): # Ganti nama variabel loop
                if count_cav_left < cav_roma_left_count:
                    _place_unit_safely(cav_roma_left_start_x + w_cav_l, cav_roma_left_start_y + d_cav_l, "Cavalry", "Roma",
                                     hp=150, attack_power=15, defense=6, attack_range=1, speed=2, name=f"RC_L{count_cav_left}", orientation=0, units_list=roman_units, current_map_width=map_w, current_map_height=map_h)
                    count_cav_left += 1
    
    if cav_roma_right_count > 0:
        cav_right_width = (cav_roma_right_count + cav_depth -1) // cav_depth
        cav_roma_right_start_x = inf_roma_start_x + inf_roma_width + 1 
        cav_roma_right_start_y = roma_front_y_base

        count_cav_right = 0
        for d_cav_r in range(cav_depth): # Ganti nama variabel loop
            for w_cav_r in range(cav_right_width): # Ganti nama variabel loop
                if count_cav_right < cav_roma_right_count:
                     _place_unit_safely(cav_roma_right_start_x + w_cav_r, cav_roma_right_start_y + d_cav_r, "Cavalry", "Roma",
                                     hp=150, attack_power=15, defense=6, attack_range=1, speed=2, name=f"RC_R{count_cav_right}", orientation=0, units_list=roman_units, current_map_width=map_w, current_map_height=map_h)
                     count_cav_right +=1

    # --- PENEMPATAN PASUKAN KARTAGO (BIRU/UNGU) ---
    # Orientasi Umum Kartago: 2 (Menghadap Selatan/Ke Bawah)
    num_carth_center_inf = int(num_carth_spearmen * 0.5) 
    num_carth_flank_inf = num_carth_spearmen - num_carth_center_inf 
    
    crescent_tip_y = carthage_front_y_base
    crescent_center_width = 6 
    crescent_center_start_x = center_map_x - crescent_center_width // 2
    
    spearmen_placed_in_crescent = 0
    for i_cc in range(crescent_center_width): # Ganti nama variabel loop
        if spearmen_placed_in_crescent < num_carth_center_inf:
            if _place_unit_safely(crescent_center_start_x + i_cc, crescent_tip_y, "Spearman", "Carthage",
                                hp=100, attack_power=11, defense=5, attack_range=1, speed=1, name=f"CS_C{i_cc}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h):
                spearmen_placed_in_crescent += 1

    num_steps_crescent_flank = 4 
    units_per_crescent_flank_total = (num_carth_center_inf - spearmen_placed_in_crescent) // 2
    
    current_x_left_cresc = crescent_center_start_x - 1
    for step_l in range(num_steps_crescent_flank): # Ganti nama variabel loop
        units_this_step_l = (units_per_crescent_flank_total + num_steps_crescent_flank -1) // num_steps_crescent_flank 
        for i_ccl in range(units_this_step_l): # Ganti nama variabel loop
            if spearmen_placed_in_crescent < num_carth_center_inf:
                place_y = crescent_tip_y + (step_l // 2) + (i_ccl//2) # Disesuaikan agar tidak terlalu mundur tajam
                place_x = current_x_left_cresc - i_ccl - (step_l //2) # Disesuaikan agar tidak terlalu melebar tajam
                if _place_unit_safely(place_x, place_y, "Spearman", "Carthage",
                                    hp=100, attack_power=11, defense=5, attack_range=1, speed=1, name=f"CS_CL{step_l}_{i_ccl}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h):
                    spearmen_placed_in_crescent += 1
        if units_this_step_l > 0: current_x_left_cresc -= (units_this_step_l + (step_l//2)) # Geser titik awal x lebih jauh


    current_x_right_cresc = crescent_center_start_x + crescent_center_width
    for step_r in range(num_steps_crescent_flank): # Ganti nama variabel loop
        units_this_step_r = (units_per_crescent_flank_total + num_steps_crescent_flank -1) // num_steps_crescent_flank
        for i_ccr in range(units_this_step_r): # Ganti nama variabel loop
            if spearmen_placed_in_crescent < num_carth_center_inf:
                place_y = crescent_tip_y + (step_r // 2) + (i_ccr//2)
                place_x = current_x_right_cresc + i_ccr + (step_r//2)
                if _place_unit_safely(place_x, place_y, "Spearman", "Carthage",
                                    hp=100, attack_power=11, defense=5, attack_range=1, speed=1, name=f"CS_CR{step_r}_{i_ccr}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h):
                    spearmen_placed_in_crescent += 1
        if units_this_step_r > 0: current_x_right_cresc += (units_this_step_r + (step_r//2))

    # Infanteri Veteran Afrika
    inf_afrika_depth = 2 
    inf_afrika_per_flank = num_carth_flank_inf // 2
    inf_afrika_width = 0
    if inf_afrika_per_flank > 0:
        inf_afrika_width = (inf_afrika_per_flank + inf_afrika_depth-1) // inf_afrika_depth
    
    # Perkiraan posisi ujung crescent untuk menempatkan infanteri Afrika
    # Ini perlu banyak penyesuaian visual!
    est_cresc_left_end_x = center_map_x - crescent_center_width//2 - (num_steps_crescent_flank * 2) - 3 
    est_cresc_rear_y = crescent_tip_y + (num_steps_crescent_flank // 2) + 2
    
    inf_afr_left_start_x = est_cresc_left_end_x - inf_afrika_width 
    inf_afr_left_start_y = est_cresc_rear_y 
    
    count_afr_left = 0
    for d_al in range(inf_afrika_depth): # Ganti nama variabel loop
        for w_al in range(inf_afrika_width): # Ganti nama variabel loop
            if count_afr_left < inf_afrika_per_flank:
                _place_unit_safely(inf_afr_left_start_x + w_al, inf_afr_left_start_y + d_al, "Spearman", "Carthage",
                                 hp=130, attack_power=13, defense=7, attack_range=1, speed=1, name=f"CS_AL{count_afr_left}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h)
                count_afr_left+=1

    est_cresc_right_end_x = center_map_x + crescent_center_width//2 + (num_steps_crescent_flank*2) + 3
    inf_afr_right_start_x = est_cresc_right_end_x 
    inf_afr_right_start_y = est_cresc_rear_y
    
    count_afr_right = 0
    inf_afrika_right_per_flank = num_carth_flank_inf - inf_afrika_per_flank
    inf_afrika_width_right = 0
    if inf_afrika_right_per_flank > 0:
         inf_afrika_width_right = (inf_afrika_right_per_flank + inf_afrika_depth -1)//inf_afrika_depth
    
    for d_ar in range(inf_afrika_depth): # Ganti nama variabel loop
        for w_ar in range(inf_afrika_width_right): # Ganti nama variabel loop
            if count_afr_right < inf_afrika_right_per_flank:
                _place_unit_safely(inf_afr_right_start_x + w_ar, inf_afr_right_start_y + d_ar, "Spearman", "Carthage",
                                 hp=130, attack_power=13, defense=7, attack_range=1, speed=1, name=f"CS_AR{count_afr_right}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h)
                count_afr_right +=1

    # Kavaleri Kartago
    cav_carth_left_count = int(num_carth_cavalry * 0.6)
    cav_carth_right_count = num_carth_cavalry - cav_carth_left_count
    cav_carth_depth = 2 # Disesuaikan

    if cav_carth_left_count > 0:
        cav_carth_left_width = (cav_carth_left_count + cav_carth_depth-1) // cav_carth_depth
        cav_carth_left_start_x = inf_afr_left_start_x - cav_carth_left_width - 2 # Jarak dari infanteri Afrika
        cav_carth_left_start_y = carthage_front_y_base + 1 # Sedikit di belakang ujung crescent
        
        count_cc_left = 0
        for d_ccl in range(cav_carth_depth): # Ganti nama variabel loop
            for w_ccl in range(cav_carth_left_width): # Ganti nama variabel loop
                if count_cc_left < cav_carth_left_count:
                    _place_unit_safely(cav_carth_left_start_x + w_ccl, cav_carth_left_start_y + d_ccl, "Cavalry", "Carthage",
                                     hp=170, attack_power=17, defense=6, attack_range=1, speed=2, name=f"CC_L{count_cc_left}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h)
                    count_cc_left +=1

    if cav_carth_right_count > 0:
        cav_carth_numidian_depth = 2 
        cav_carth_right_width = (cav_carth_right_count + cav_carth_numidian_depth-1) // cav_carth_numidian_depth
        cav_carth_right_start_x = inf_afr_right_start_x + inf_afrika_width_right + 2
        cav_carth_right_start_y = carthage_front_y_base + 1

        count_cc_right = 0
        for d_ccr in range(cav_carth_numidian_depth): # Ganti nama variabel loop
            for w_ccr in range(cav_carth_right_width): # Ganti nama variabel loop
                 if count_cc_right < cav_carth_right_count:
                    _place_unit_safely(cav_carth_right_start_x + w_ccr, cav_carth_right_start_y + d_ccr, "Cavalry", "Carthage",
                                     hp=140, attack_power=14, defense=4, attack_range=1, speed=3, name=f"CC_R{count_cc_right}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h)
                    count_cc_right +=1
    
    # Pemanah Kartago
    arch_carth_start_x = center_map_x - num_carth_archers // 2
    arch_carth_y = carthage_front_y_base - 1 
    for i_ca in range(num_carth_archers): # Ganti nama variabel loop
        _place_unit_safely(arch_carth_start_x + i_ca, arch_carth_y, "Archer", "Carthage",
                             hp=70, attack_power=9, defense=2, attack_range=6, speed=1, name=f"CA_{i_ca}", orientation=2, units_list=carthaginian_units, current_map_width=map_w, current_map_height=map_h)

    print(f"Total Roma ditempatkan: {len(roman_units)} dari {num_roman_spearmen+num_roman_cavalry+num_roman_archers} diminta.")
    print(f"Total Kartago ditempatkan: {len(carthaginian_units)} dari {num_carth_spearmen+num_carth_cavalry+num_carth_archers} diminta.")
    
    return roman_units, carthaginian_units

# --- Fungsi Helper Tampilan ---
def draw_grid(screen):
    for x in range(0, SCREEN_WIDTH, GRID_SIZE):
        pygame.draw.line(screen, GREY, (x, 0), (x, SCREEN_HEIGHT))
    for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
        pygame.draw.line(screen, GREY, (0, y), (SCREEN_WIDTH, y))

def display_stats(screen, roman_units, carthaginian_units, font, game_winner, victory_condition):
    roman_alive_count = sum(1 for u in roman_units if not u.is_destroyed)
    carthaginian_alive_count = sum(1 for u in carthaginian_units if not u.is_destroyed)

    text_roman = font.render(f"Roma: {roman_alive_count}", True, RED)
    text_carthage = font.render(f"Kartago: {carthaginian_alive_count}", True, BLUE)
    screen.blit(text_roman, (10, 10))
    screen.blit(text_carthage, (10, 35))

    if ENABLE_MORALE:
        surviving_romans = [u for u in roman_units if not u.is_destroyed]
        avg_roman_morale = 0
        if surviving_romans: avg_roman_morale = sum(u.morale for u in surviving_romans) / len(surviving_romans)
        
        surviving_carthaginians = [u for u in carthaginian_units if not u.is_destroyed]
        avg_carthaginian_morale = 0
        if surviving_carthaginians: avg_carthaginian_morale = sum(u.morale for u in surviving_carthaginians) / len(surviving_carthaginians)

        text_roman_morale = font.render(f"Moral Roma: {avg_roman_morale:.1f}", True, RED)
        text_carthage_morale = font.render(f"Moral Kartago: {avg_carthaginian_morale:.1f}", True, BLUE)
        screen.blit(text_roman_morale, (10, 60))
        screen.blit(text_carthage_morale, (10, 85))

    if game_winner:
        winner_message_lines = []
        if game_winner == "Draw":
            winner_message_lines.append(f"SERI!")
            winner_message_lines.append(f"{victory_condition}")
        else:
            winner_message_lines.append(f"{game_winner.upper()} MENANG!")
            winner_message_lines.append(f"{victory_condition}")
        
        y_offset = 0
        for line in winner_message_lines:
            winner_text_surface = font.render(line, True, WHITE)
            text_rect = winner_text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + y_offset))
            screen.blit(winner_text_surface, text_rect)
            y_offset += font.get_height() + 2


# --- Loop Utama Simulasi ---
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Simulasi Pertempuran Cannae")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28) 

    current_map_width = SCREEN_WIDTH // GRID_SIZE
    current_map_height = SCREEN_HEIGHT // GRID_SIZE
    print(f"Dimensi Peta: Lebar={current_map_width} sel, Tinggi={current_map_height} sel")

    # --- Jumlah Unit (SESUAIKAN INI!) ---
    # Mungkin perlu dikurangi jika peta terlalu kecil untuk formasi Cannae
    num_roman_spearmen = 50  # Contoh: 10 lebar x 5 dalam
    num_roman_cavalry = 8    # 4 per sayap, @ 2 dalam = 2 lebar
    num_roman_archers = 10   # 5 per baris, 2 baris
    
    num_carth_spearmen = 60  # Untuk crescent dan veteran Afrika
    num_carth_cavalry = 12   # Lebih banyak untuk Kartago
    num_carth_archers = 8    

    roman_units, carthaginian_units = setup_units_camae_formation(
        num_roman_spearmen, num_roman_cavalry, num_roman_archers,
        num_carth_spearmen, num_carth_cavalry, num_carth_archers,
        current_map_width, current_map_height # Kirim dimensi peta
    )
    all_units = roman_units + carthaginian_units
    
    game_winner = None 
    victory_condition = "" 
    iteration_count = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: running = False
        
        if not game_winner: 
            iteration_count += 1
            # print(f"--- Iterasi {iteration_count} ---")

            current_turn_units = [u for u in all_units if not u.is_destroyed]
            random.shuffle(current_turn_units)

            for unit in current_turn_units:
                enemy_list_for_unit = []
                if unit.faction == "Roma":
                    enemy_list_for_unit = [u for u in carthaginian_units if not u.is_destroyed]
                else: 
                    enemy_list_for_unit = [u for u in roman_units if not u.is_destroyed]
                unit.update(all_units, enemy_list_for_unit)
            
            # Cek Kondisi Kemenangan
            if ENABLE_MORALE and not game_winner:
                surviving_romans = [u for u in roman_units if not u.is_destroyed]
                if surviving_romans: 
                    avg_roman_morale = sum(u.morale for u in surviving_romans) / len(surviving_romans)
                    if avg_roman_morale < TEAM_MORALE_COLLAPSE_THRESHOLD:
                        game_winner = "Carthage"
                        victory_condition = f"Moral Roma Hancur (rata-rata: {avg_roman_morale:.1f})"
                
                if not game_winner: 
                    surviving_carthaginians = [u for u in carthaginian_units if not u.is_destroyed]
                    if surviving_carthaginians:
                        avg_carthaginian_morale = sum(u.morale for u in surviving_carthaginians) / len(surviving_carthaginians)
                        if avg_carthaginian_morale < TEAM_MORALE_COLLAPSE_THRESHOLD:
                            game_winner = "Roma"
                            victory_condition = f"Moral Kartago Hancur (rata-rata: {avg_carthaginian_morale:.1f})"
            
            if not game_winner:
                roman_alive_count = sum(1 for u in roman_units if not u.is_destroyed)
                carthaginian_alive_count = sum(1 for u in carthaginian_units if not u.is_destroyed)

                if roman_alive_count == 0 and carthaginian_alive_count > 0:
                    game_winner = "Carthage"; victory_condition = "Pasukan Roma Dimusnahkan!"
                elif carthaginian_alive_count == 0 and roman_alive_count > 0:
                    game_winner = "Roma"; victory_condition = "Pasukan Kartago Dimusnahkan!"
                elif roman_alive_count == 0 and carthaginian_alive_count == 0:
                    game_winner = "Draw"; victory_condition = "Pemusnahan Bersama!"
            
            if game_winner:
                 print(f"GAME OVER: {game_winner if game_winner != 'Draw' else 'SERI'}! {victory_condition}")


        screen.fill(BLACK)
        draw_grid(screen)
        for unit in all_units: unit.draw(screen)
        display_stats(screen, roman_units, carthaginian_units, font, game_winner, victory_condition)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()