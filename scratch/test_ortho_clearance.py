for ortho in [3.80, 3.85, 3.90]:
    for cam_y in [-0.30, -0.32, -0.35]:
        ppu = 1080.0 / (2.0 * ortho)
        y_min = cam_y - ortho
        row0_bot = (-2.5 - y_min) * ppu
        row4_top = (+2.5 - y_min) * ppu
        rb_clear = row0_bot - 193.1
        ca_clear = row0_bot - 225.8
        tb_clear = 972.0 - row4_top
        half_w = ortho * (16.0 / 9.0)
        c8_right = (4.5 - (-half_w)) * ppu
        dp_clear = 1598.7 - c8_right
        print(f"Ortho={ortho:.2f}, CamY={cam_y:.2f} -> CaClear={ca_clear:5.1f}px, RbClear={rb_clear:5.1f}px, TbClear={tb_clear:5.1f}px, DpClear={dp_clear:5.1f}px")
