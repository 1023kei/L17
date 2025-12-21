import pyxel

# 画面サイズ
W = 200
H = 190

# プレイヤー（パドル）の位置と大きさ
pad_x = 70
pad_y = H-10
pad_u = 0
pad_v = 0
pad_w = 20
pad_h = 4

# ボールの位置と速さ
ball_x = 80
ball_y = 60
vx = 1
vy = 1

def update():
    global pad_x, ball_x, ball_y, vx, vy, pad_u, pad_w

    old_w = pad_w

    # --- パドルの操作 ---
    if pyxel.btn(pyxel.KEY_LEFT):
        pad_x -= 2
    if pyxel.btn(pyxel.KEY_RIGHT):
        pad_x += 2
    if pyxel.btn(pyxel.KEY_SPACE):
        pad_u = 6
        pad_w = 8
    else:
        pad_u =0
        pad_w =20
    if old_w != pad_w:
        pad_x += (old_w - pad_w)/2

    # --- ボールの移動 ---
    ball_x += vx
    ball_y += vy

    # --- 壁との反射 ---
    if ball_x < 0 or ball_x > W - 3:
        vx = -vx
    if ball_y < 0:
        vy = -vy

    # --- パドルとの当たり判定 ---    
    if ((pad_x <= ball_x and ball_x <= pad_x + pad_w) and
        (pad_y - 3 <= ball_y and ball_y <= pad_y)):
        vy = -vy

    # --- 下に落ちたらリセット ---
    if ball_y > H:
        # 初期位置にもどす
        ball_x = 80
        ball_y = 60
        vx = 1
        vy = 1


def draw():
    
    pyxel.cls(0)
    pyxel.text(20, 10, "homerundarby", 7)
    pyxel.line(1,95,100,190,7)
    pyxel.circ(W/2,H,W/2+45,7)
    pyxel.circ(W/2,H,W/2+42,0)
    

    # パドル
    pyxel.blt(pad_x, pad_y, 0, pad_u, pad_v, pad_w, pad_h, 0)

    # ボール
    pyxel.rect(ball_x, ball_y, 3, 3, 10)

pyxel.init(W, H, title="PONG Sample")
pyxel.load("items.pyxres")
pyxel.run(update, draw)