import json

with open('corne_definition.json', 'r') as f:
    def_data = json.load(f)

# Left half:
# Row 0: 0,0 (TAB), 0,1 (Q), 0,2 (W), 0,3 (E), 0,4 (R), 0,5 (T)
# Row 1: 1,0 (LCTRL), 1,1 (A), 1,2 (S), 1,3 (D), 1,4 (F), 1,5 (G)
# Row 2: 2,0 (LSHFT), 2,1 (Z), 2,2 (X), 2,3 (C), 2,4 (V), 2,5 (B)
# Row 3: 3,3 (LGUI), 3,4 (MO 1), 3,5 (SPACE)

# Right half:
# Row 4: 4,0 (BSPC), 4,1 (P), 4,2 (O), 4,3 (I), 4,4 (U), 4,5 (Y)
# Row 5: 5,0 (QUOT), 5,1 (SCLN), 5,2 (L), 5,3 (K), 5,4 (J), 5,5 (H)
# Row 6: 6,0 (ESC), 6,1 (SLSH), 6,2 (DOT), 6,3 (COMM), 6,4 (M), 6,5 (N)
# Row 7: 7,3 (RET), 7,4 (RALT), 7,5 (MO 2)

# Helper to build 8x6 matrix for a layer
def make_8x6_layer(left_rows, left_thumbs, right_rows, right_thumbs):
    # matrix is 8 rows x 6 cols
    m = [[0]*6 for _ in range(8)]
    # Left
    for r in range(3):
        for c in range(6):
            m[r][c] = left_rows[r][c]
    m[3][3] = left_thumbs[0]
    m[3][4] = left_thumbs[1]
    m[3][5] = left_thumbs[2]

    # Right
    for r in range(3):
        for c in range(6):
            m[4+r][c] = right_rows[r][c]
    m[7][3] = right_thumbs[0]
    m[7][5] = right_thumbs[1] # Note in KLE: 7,5 is inner, 7,4 is outer
    m[7][4] = right_thumbs[2]
    return m

# QMK Keycodes:
# TAB=43, Q=20, W=26, E=8, R=21, T=23, Y=28, U=24, I=12, O=18, P=19, BSPC=42
# LCTRL=224, A=4, S=22, D=7, F=9, G=10, H=11, J=13, K=14, L=15, SCLN=51, QUOT=52
# LSHFT=225, Z=29, X=27, C=6, V=25, B=5, N=17, M=16, COMM=54, DOT=55, SLSH=56, ESC=41
# LGUI=227, MO1=0x5221, SPACE=44, RET=40, MO2=0x5222, RALT=230

# Layer 0:
l0_left = [
    [43, 20, 26, 8, 21, 23],
    [224, 4, 22, 7, 9, 10],
    [225, 29, 27, 6, 25, 5]
]
l0_left_thumb = [227, 0x5221, 44] # GUI, MO(1), SPC

l0_right = [
    [42, 19, 18, 12, 24, 28], # 4,0=BSPC, 4,1=P, 4,2=O, 4,3=I, 4,4=U, 4,5=Y
    [52, 51, 15, 14, 13, 11], # 5,0=', 5,1=;, 5,2=L, 5,3=K, 5,4=J, 5,5=H
    [41, 56, 55, 54, 16, 17]  # 6,0=ESC, 6,1=/, 6,2=., 6,3=,, 6,4=M, 6,5=N
]
l0_right_thumb = [40, 0x5222, 230] # 7,3=RET, 7,5=MO(2), 7,4=RALT

# Layer 1 (Lower):
# 1..5 left, 6..0 right, del right
# LEFT, DOWN, UP, RIGHT on H,J,K,L -> 5,5=LEFT(80), 5,4=DOWN(81), 5,3=UP(82), 5,2=RIGHT(79)
# 4,0=BSPC(42), 5,0=DEL(76)
l1_left = [
    [43, 30, 31, 32, 33, 34], # TAB, 1, 2, 3, 4, 5
    [1, 1, 1, 1, 1, 1],
    [225, 1, 1, 1, 1, 1]
]
l1_left_thumb = [227, 1, 44]

l1_right = [
    [42, 39, 38, 37, 36, 35], # BSPC, 0, 9, 8, 7, 6
    [76, 1, 79, 82, 81, 80],  # DEL, trans, RIGHT, UP, DOWN, LEFT
    [1, 1, 1, 1, 1, 1]
]
l1_right_thumb = [40, 1, 230]

# Layer 2 (Raise):
# ! @ # $ %  |  ^ & * ( ) BSPC
# - = [ ] \ `
# _ + { } | ~
KC_EXLM = 0x021E
KC_AT = 0x021F
KC_HASH = 0x0220
KC_DLR = 0x0221
KC_PERC = 0x0222
KC_CIRC = 0x0223
KC_AMPR = 0x0224
KC_ASTR = 0x0225
KC_LPRN = 0x0226
KC_RPRN = 0x0227
KC_MINS = 45
KC_EQL = 46
KC_LBKT = 47
KC_RBKT = 48
KC_BSLS = 49
KC_GRV = 53
KC_UNDS = 0x022D
KC_PLUS = 0x022E
KC_LCBR = 0x022F
KC_RCBR = 0x0230
KC_PIPE = 0x0231
KC_TILD = 0x0235

l2_left = [
    [43, KC_EXLM, KC_AT, KC_HASH, KC_DLR, KC_PERC],
    [224, 1, 1, 1, 1, 1],
    [225, 1, 1, 1, 1, 1]
]
l2_left_thumb = [227, 1, 44]

l2_right = [
    [42, KC_RPRN, KC_LPRN, KC_ASTR, KC_AMPR, KC_CIRC],
    [KC_GRV, KC_BSLS, KC_RBKT, KC_LBKT, KC_EQL, KC_MINS],
    [KC_TILD, KC_PIPE, KC_RCBR, KC_LCBR, KC_PLUS, KC_UNDS]
]
l2_right_thumb = [40, 1, 230]

keymap_3d = [
    make_8x6_layer(l0_left, l0_left_thumb, l0_right, l0_right_thumb),
    make_8x6_layer(l1_left, l1_left_thumb, l1_right, l1_right_thumb),
    make_8x6_layer(l2_left, l2_left_thumb, l2_right, l2_right_thumb)
]

corne_demo = {
    'name': 'Corne Keyboard',
    'uid': 'corne-zmk-demo',
    'definition': def_data,
    'keymap': keymap_3d,
    'layerCount': 3,
    'encoders': {},
    'settings': {},
    'tapDances': [],
    'layoutOptionsValue': 0
}

with open('corne_standalone_data.json', 'w') as f:
    json.dump(corne_demo, f, indent=2)

print('Updated corne_standalone_data.json successfully with 8x6 matrix!')
