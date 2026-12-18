# -*- coding: utf-8 -*-
"""Sinh corne_standalone_data.json từ layout Corne 42-key 4 layer (đồng bộ config/corne.keymap).

LƯU Ý: ZMK behavior không tương đương 1-1 QMK keycode. Dữ liệu này là APPROXIMATION
cho visualizer/practice, không phải VIA remap tương thích firmware:
  - HRM (hml/hmr/hml_f/hmr_f)          -> mod-tap QMK (LGUI_T...)
  - key_repeat                          -> QK_REPEAT 0x7C79 (Rep)
  - caps_word (combo F+J)               -> QK_CAPS_WORD 0x7C73
  - &mo n                               -> MO(n) 0x522n
  - &to n                               -> TO(n) 0x510n... dùng 0x5000|n
  - &tog 3 / &tog_off 3                 -> TG(3) 0x6003 (approx: cả hai là "toggle")
  - &sl 3                               -> OSL(3) 0x5283
  - &mkp RCLK                           -> KC_BTN2 0xD2 (label M2)
  - macro_lte / macro_gte               -> KC_LABK/KC_RABK (hiển thị ký tự đầu; macro gửi <= >=)
  - bt BT_CLR / BT_SEL n                -> KC_TRNS (không có keycode tương đương)
  - space_exit                          -> KC_SPC (hiển thị Space+ thoát; macro gửi Space rồi &to 0)
  - ht_screenshot                       -> KC_PSCR (tap = PrtSc; hold = GUI+Shift+S)
"""
import json

with open('corne_definition.json', 'r') as f:
    def_data = json.load(f)

# ===== QMK keycode (chỉ dùng cho visualizer — KHÔNG phải firmware) =====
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
KC_BTN2 = 0xD2  # mouse right, L1 pos35 (&mkp RCLK)
KC_APP = 0x65   # Application/Context Menu keyboard key, L0 pos35 (&kp K_APP)

# Helpers: encoding QMK dạng decode() trong extension hiểu được
def MT(mods, base):        # mod-tap (approx HRM)
    return 0x2000 | (mods << 8) | base
def MODC(mods, base):      # mod + key (LC(...), LG(...), LA(...), LS(...))
    return 0x8000 | (mods << 8) | base
MOD_LCTL, MOD_LSFT, MOD_LALT, MOD_LGUI = 0x01, 0x02, 0x04, 0x08
def MO(n): return 0x5220 | n
def TO(n): return 0x5000 | n
def TG(n): return 0x6000 | n     # approx &tog 3 / &tog_off 3
def OSL(n): return 0x5280 | n    # approx &sl 3
QK_REPEAT = 0x7C79               # approx &key_repeat
QK_CAPS_WORD = 0x7C73            # combo F+J

LC = lambda b: MODC(MOD_LCTL, b)
LG = lambda b: MODC(MOD_LGUI, b)
LCA = lambda b: MODC(MOD_LALT, b)
LS_ = lambda b: MODC(MOD_LSFT, b)
LCS = lambda b: MODC(MOD_LCTL | MOD_LSFT, b)
LGS = lambda b: MODC(MOD_LGUI | MOD_LSFT, b)

# ===== Layout theo config/corne.keymap — flat 42 positions 0..41 mỗi layer =====
# Row1: 00-11, Row2: 12-23, Row3: 24-35, Thumbs: 36-41
L0 = [
    KC_ESC, KC_Q, KC_W, KC_E, KC_R, KC_T,             KC_Y, KC_U, KC_I, KC_O, KC_P, KC_DEL,
    LC(KC_LSHIFT), MT(MOD_LGUI, KC_A), MT(MOD_LALT, KC_S), MT(MOD_LCTL, KC_D), MT(MOD_LSFT, KC_F), KC_G,
                                                      KC_H, MT(MOD_LSFT, KC_J), MT(MOD_LCTL, KC_K), MT(MOD_LALT, KC_L), MT(MOD_LGUI, KC_SCLN), KC_QUOT,
    LC(KC_QUOT), KC_Z, KC_X, KC_C, KC_V, KC_B,        KC_N, KC_M, KC_EXLM, 0x0237, KC_SLSH, KC_APP,
    MO(1), MO(2), KC_TAB, KC_ENT, KC_SPC, QK_REPEAT,
]
# (32: mod-morph ,->! => EXLM; 33: .->? => QMARK 0x0237)
L0[32] = KC_EXLM
L0[33] = 0x0237  # KC_QUES (shifted dot)

L1 = [
    KC_ESC, LG(KC_Q), LG(KC_W), LG(KC_E), LG(KC_R), LG(KC_T),
                                                      KC_HOME, KC_PGDN, KC_PGUP, KC_END, KC_PSCR, KC_DEL,
    LC(KC_LSHIFT), KC_LGUI, KC_LALT, KC_LCTRL, KC_LSHIFT, LC(KC_B),
                                                      KC_LEFT, KC_DOWN, KC_UP, KC_RIGHT, LC(KC_W), LCS(KC_T),
    LC(KC_Y), LC(KC_Z), LC(KC_X), LC(KC_C), LC(KC_V), LC(KC_A),
                                                      LC(KC_PGUP), LC(KC_PGDN), LCS(KC_LEFT), LCS(KC_RIGHT), LCA(KC_TAB), KC_BTN2,
    KC_TRNS, KC_TRNS, KC_TAB, KC_BSPC, KC_SPC, KC_ENT,
]
L1[10] = KC_PSCR  # ht_screenshot: tap = PrtSc, hold = GUI+Shift+S (approx)

L2 = [
    KC_ESC, KC_EXLM, KC_AT, KC_HASH, KC_DLR, KC_PERC, KC_CIRC, KC_AMPR, KC_LCBR, KC_RCBR, KC_ASTR, KC_DEL,
    LC(KC_LSHIFT), KC_UNDS, KC_TILD, KC_BSLS, KC_PIPE, KC_PLUS,
                                                      KC_MINS, KC_EQL, KC_LBKT, KC_RBKT, KC_COLN, TG(3),
    OSL(3), KC_GRV, KC_SCLN, KC_LABK, KC_RABK, KC_DQT, KC_LABK, KC_RABK, KC_LPRN, KC_RPRN, 0x0237, KC_QUOT,
    KC_TRNS, KC_TRNS, KC_TAB, KC_ENT, KC_SPC, QK_REPEAT,
]
# 30/31 là macro <= / >= — hiển thị ký tự đầu (macro gửi 2 ký tự)
L2[30] = KC_LABK
L2[31] = KC_RABK
L2[34] = 0x0237  # ?

L3 = [
    KC_F12, KC_F1, KC_F2, KC_F3, KC_F4, KC_F5,       KC_PLUS, KC_7, KC_8, KC_9, KC_ASTR, KC_DEL,
    KC_ESC, KC_F6, KC_F7, KC_F8, KC_F9, KC_F10,      KC_MINS, KC_4, KC_5, KC_6, KC_SLSH, TG(3),
    KC_NO, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_F11,  # 24 = &none (BT_CLR giờ là combo Esc+F11); 25-28 = BT
                                                      KC_PERC, KC_1, KC_2, KC_3, KC_EQL, KC_DOT,
    TO(0), KC_0, KC_TAB, KC_BSPC, KC_SPC, KC_ENT,     # 40 = space_exit (approx)
]

LAYERS = [L0, L1, L2, L3]
for layer in LAYERS:
    assert len(layer) == 42, f"Layer phải có 42 positions, thấy {len(layer)}"

# ===== Chuyển 42 positions -> ma trận 8x6 (nửa phải đảo cột) =====
POS_TO_MATRIX = {}
for c in range(6):
    POS_TO_MATRIX[c] = (0, c)
    POS_TO_MATRIX[12 + c] = (1, c)
    POS_TO_MATRIX[24 + c] = (2, c)
    POS_TO_MATRIX[6 + c] = (4, 5 - c)
    POS_TO_MATRIX[18 + c] = (5, 5 - c)
    POS_TO_MATRIX[30 + c] = (6, 5 - c)
POS_TO_MATRIX[36] = (3, 3)
POS_TO_MATRIX[37] = (3, 4)
POS_TO_MATRIX[38] = (3, 5)
POS_TO_MATRIX[39] = (7, 3)
POS_TO_MATRIX[40] = (7, 4)
POS_TO_MATRIX[41] = (7, 5)

def make_8x6(layer):
    m = [[KC_NO] * 6 for _ in range(8)]
    for pos, (r, c) in POS_TO_MATRIX.items():
        m[r][c] = layer[pos]
    return m

keymap_3d = [make_8x6(layer) for layer in LAYERS]

corne_demo = {
    'name': 'Corne Keyboard 42-key',
    'uid': 'corne-zmk-demo',
    'definition': def_data,
    'keymap': keymap_3d,
    'layerCount': 4,
    'encoders': {},
    'settings': {},
    'tapDances': [],
    'layoutOptionsValue': 0,
    'notes': ('Approximation QMK keycodes của ZMK keymap v4 (2 momentary thumbs + L3 Lock/One-shot). '
              'HRM=mod-tap, Repeat=0x7C79, &tog/&tog_off=TG(3), &sl=OSL(3), RCLK=BTN2, '
              'macro <=/>= hiển thị ký tự đầu, BT & space_exit không có keycode tương đương. '
              'V5: L0-35 = K_APP (0x65 Menu), L1-35 = BTN2; combo aggressive 18-35ms layers=<0>; HRM 250/200ms. '
              'BT_CLR = combo Esc+F11 (L3-only), pos24 = none; thumb 39=Enter, 41=Repeat (L0/L2).'),
}

with open('corne_standalone_data.json', 'w') as f:
    json.dump(corne_demo, f, indent=2)

print('Updated corne_standalone_data.json — 4 layers x 42 keys (Corne 42-key, ZMK v4 layout)!')

# ===== corne_via_layout.json: VIA-style backup (4 layers, 42 positions/layer) =====
def hexstr(n):
    return f"0x{n:04X}"

via_layers = [[hexstr(kc) for kc in layer] for layer in LAYERS]
via = {
    "name": "Corne Keyboard",
    "vendorProductId": 0,
    "macros": [],
    "layers": via_layers,
    "metadata": {
        "warning": "Dữ liệu visualizer/approximation — ZMK behavior (HRM, Repeat, tog_off, macro <= >=, BT, space_exit) không có keycode VIA tương đương chính xác.",
    },
}
with open('config/corne_via_layout.json', 'w') as f:
    json.dump(via, f, indent=2)

print('Updated config/corne_via_layout.json — 4 layers x 42 positions!')
