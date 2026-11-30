import json

with open('corne_definition.json', 'r') as f:
    def_data = json.load(f)

# ===== Keymap 34-key + 6 macro (commit 94f7120) =====
# Left half:
# Row 0: 0,0 (ESC), 0,1 (Q), 0,2 (W), 0,3 (E), 0,4 (R), 0,5 (T)
# Row 1: 1,0 (CTRL+SHIFT), 1,1 (A/GUI), 1,2 (S/ALT), 1,3 (D/CTRL), 1,4 (F/SHFT), 1,5 (G)
# Row 2: 2,0 (REPEAT), 2,1 (Z), 2,2 (X), 2,3 (C), 2,4 (V), 2,5 (B)
# Row 3 thumbs: 3,3 (none), 3,4 (SP/L1), 3,5 (TAB/L3)
# Right half (reversed):
# Row 4: 4,0 (DEL), 4,1 (P), 4,2 (O), 4,3 (I), 4,4 (U), 4,5 (Y)
# Row 5: 5,0 ('), 5,1 (;), 5,2 (L), 5,3 (K), 5,4 (J), 5,5 (H)
# Row 6: 6,0 (WIN+V), 6,1 (/), 6,2 (.), 6,3 (,), 6,4 (M), 6,5 (N)
# Row 7 thumbs: 7,3 (ENT/L3), 7,4 (BSP/L2), 7,5 (none)

# QMK keycodes
KC_NO = 0; KC_TRNS = 1
KC_ESC = 41; KC_TAB = 43; KC_BSPC = 42; KC_DEL = 76; KC_ENT = 40; KC_SPC = 44
KC_Q = 20; KC_W = 26; KC_E = 8; KC_R = 21; KC_T = 23; KC_Y = 28; KC_U = 24
KC_I = 12; KC_O = 18; KC_P = 19; KC_A = 4; KC_S = 22; KC_D = 7; KC_F = 9
KC_G = 10; KC_H = 11; KC_J = 13; KC_K = 14; KC_L = 15; KC_Z = 29; KC_X = 27
KC_C = 6; KC_V = 25; KC_B = 5; KC_N = 17; KC_M = 16
KC_SCLN = 51; KC_QUOT = 52; KC_COMM = 54; KC_DOT = 55; KC_SLSH = 56; KC_GRV = 53
KC_LCTRL = 224; KC_LSHIFT = 225; KC_LALT = 226; KC_LGUI = 227
KC_MINS = 45; KC_EQL = 46; KC_LBKT = 47; KC_RBKT = 48; KC_BSLS = 49
KC_EXLM = 0x021E; KC_AT = 0x021F; KC_HASH = 0x0220; KC_DLR = 0x0221
KC_PERC = 0x0222; KC_CIRC = 0x0223; KC_AMPR = 0x0224; KC_ASTR = 0x0225
KC_LPRN = 0x0226; KC_RPRN = 0x0227; KC_UNDS = 0x022D; KC_PLUS = 0x022E
KC_LCBR = 0x022F; KC_RCBR = 0x0230; KC_PIPE = 0x0231; KC_COLN = 0x0233
KC_DQT = 0x0234; KC_TILD = 0x0235; KC_LABK = 0x0236; KC_RABK = 0x0237
KC_F1, KC_F2, KC_F3, KC_F4, KC_F5, KC_F6 = 58, 59, 60, 61, 62, 63
KC_F7, KC_F8, KC_F9, KC_F10, KC_F11, KC_F12 = 64, 65, 66, 67, 68, 69
KC_1, KC_2, KC_3, KC_4, KC_5 = 30, 31, 32, 33, 34
KC_6, KC_7, KC_8, KC_9, KC_0 = 35, 36, 37, 38, 39
KC_HOME = 78; KC_END = 77; KC_PGUP = 82; KC_PGDN = 81; KC_PSCR = 70; KC_INS = 73
KC_LEFT = 80; KC_DOWN = 81; KC_UP = 82; KC_RIGHT = 79
KC_MPRV = 115; KC_MPLY = 114; KC_MNXT = 113; KC_VOLD = 129; KC_VOLUP = 130; KC_MUTE = 131
MO1 = 0x5221; MO3 = 0x5223

def make_8x6_layer(left_rows, left_thumbs, right_rows, right_thumbs):
    m = [[0]*6 for _ in range(8)]
    for r in range(3):
        for c in range(6):
            m[r][c] = left_rows[r][c]
    m[3][3] = left_thumbs[0]
    m[3][4] = left_thumbs[1]
    m[3][5] = left_thumbs[2]
    for r in range(3):
        for c in range(6):
            m[4+r][c] = right_rows[r][c]
    m[7][3] = right_thumbs[0]
    m[7][5] = right_thumbs[1]  # 7,5 inner
    m[7][4] = right_thumbs[2]  # 7,4 outer
    return m

# ===== Layer 0: QWERTY (34-key + 6 macro cột ngoài) =====
l0_left = [
    [KC_ESC, KC_Q, KC_W, KC_E, KC_R, KC_T],
    [KC_LCTRL, KC_A, KC_S, KC_D, KC_F, KC_G],      # 1,0 = macro Ctrl+Shift (hiển thị Ctrl)
    [KC_TRNS, KC_Z, KC_X, KC_C, KC_V, KC_B]        # 2,0 = macro Repeat
]
l0_left_thumb = [KC_NO, KC_SPC, KC_TAB]            # none, SP/L1, TAB/L3

l0_right = [
    [KC_DEL, KC_P, KC_O, KC_I, KC_U, KC_Y],        # 4,0 = macro Del
    [KC_QUOT, KC_SCLN, KC_L, KC_K, KC_J, KC_H],    # 5,0 = macro '
    [KC_V, KC_SLSH, KC_DOT, KC_COMM, KC_M, KC_N]   # 6,0 = macro Win+V (hiển thị V)
]
l0_right_thumb = [KC_ENT, KC_NO, KC_BSPC]          # ENT/L3, none, BSP/L2

# ===== Layer 1: NAV-WM (macro cột ngoài giữ nguyên) =====
l1_left = [
    [KC_ESC, KC_Q, KC_W, KC_E, KC_R, KC_T],        # Win+Q.. hiển thị chữ
    [KC_LCTRL, KC_LGUI, KC_LALT, KC_LCTRL, KC_LSHIFT, KC_B],
    [KC_TRNS, KC_MPRV, KC_MPLY, KC_MNXT, KC_VOLD, KC_VOLUP]
]
l1_left_thumb = [KC_NO, KC_TRNS, KC_TRNS]

l1_right = [
    [KC_DEL, KC_PSCR, KC_END, KC_PGUP, KC_PGDN, KC_HOME],
    [KC_QUOT, KC_INS, KC_RIGHT, KC_UP, KC_DOWN, KC_LEFT],
    [KC_V, KC_TAB, KC_TAB, KC_MUTE, KC_RIGHT, KC_LEFT]  # Alt+Tab/Alt+ShTab hiển thị TAB
]
l1_right_thumb = [KC_TRNS, KC_NO, MO3]

# ===== Layer 2: SYMBOL =====
l2_left = [
    [KC_ESC, KC_EXLM, KC_AT, KC_HASH, KC_DLR, KC_PERC],
    [KC_LCTRL, KC_UNDS, KC_TILD, KC_BSLS, KC_PIPE, KC_PLUS],
    [KC_TRNS, KC_GRV, KC_SCLN, KC_LABK, KC_RABK, KC_DQT]
]
l2_left_thumb = [KC_NO, KC_TRNS, KC_TRNS]

l2_right = [
    [KC_DEL, KC_ASTR, KC_RCBR, KC_LCBR, KC_AMPR, KC_CIRC],
    [KC_QUOT, KC_COLN, KC_RBKT, KC_LBKT, KC_EQL, KC_MINS],
    [KC_V, KC_TRNS, KC_RPRN, KC_LPRN, KC_TRNS, KC_TRNS]
]
l2_right_thumb = [KC_TRNS, KC_NO, KC_BSPC]

# ===== Layer 3: NUM-FN (tri-layer / TAB / ENTER hold) =====
l3_left = [
    [KC_F12, KC_F1, KC_F2, KC_F3, KC_F4, KC_F5],
    [KC_TRNS, KC_F6, KC_F7, KC_F8, KC_F9, KC_F10],
    [KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_F11]
]
l3_left_thumb = [KC_NO, KC_TRNS, KC_TRNS]

l3_right = [
    [KC_ESC, KC_ASTR, KC_PLUS, KC_9, KC_8, KC_7],
    [KC_TRNS, KC_SLSH, KC_MINS, KC_6, KC_5, KC_4],
    [KC_EQL, KC_DOT, KC_0, KC_3, KC_2, KC_1]
]
l3_right_thumb = [KC_TRNS, KC_NO, KC_TRNS]

keymap_3d = [
    make_8x6_layer(l0_left, l0_left_thumb, l0_right, l0_right_thumb),
    make_8x6_layer(l1_left, l1_left_thumb, l1_right, l1_right_thumb),
    make_8x6_layer(l2_left, l2_left_thumb, l2_right, l2_right_thumb),
    make_8x6_layer(l3_left, l3_left_thumb, l3_right, l3_right_thumb)
]

corne_demo = {
    'name': 'Corne Keyboard 34-key',
    'uid': 'corne-zmk-demo',
    'definition': def_data,
    'keymap': keymap_3d,
    'layerCount': 4,
    'encoders': {},
    'settings': {},
    'tapDances': [],
    'layoutOptionsValue': 0
}

with open('corne_standalone_data.json', 'w') as f:
    json.dump(corne_demo, f, indent=2)

print('Updated corne_standalone_data.json — 4 layers, 34-key + 6 macro!')
