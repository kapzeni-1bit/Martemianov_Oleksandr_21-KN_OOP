"""Генерує diagram_11_2.png (діаграма класів) та diagram_11_3.png (послідовності).

Запуск: python ch11_uml_solid/make_diagrams.py   (потрібен Pillow)
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = r"C:\Windows\Fonts"


def font(name, size):
    for candidate in (os.path.join(FONTS, name), name):
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default()


F = font("arial.ttf", 18)
FB = font("arialbd.ttf", 20)
FI = font("ariali.ttf", 17)
FS = font("arial.ttf", 16)
FM = font("consola.ttf", 17)
BLACK, WHITE = (30, 30, 30), (255, 255, 255)
HEAD, BODY = (206, 224, 250), (250, 252, 255)


# ---------------------------------------------------------------- класи
class Box:
    def __init__(self, x, y, w, name, attrs=(), methods=(), stereotype=None):
        self.x, self.y, self.w = x, y, w
        self.name, self.attrs, self.methods, self.stereotype = name, attrs, methods, stereotype
        self.head_h = 56 if stereotype else 38
        self.attr_h = max(len(attrs), 1) * 26 + 12
        self.meth_h = max(len(methods), 1) * 26 + 12
        self.h = self.head_h + self.attr_h + self.meth_h

    def side(self, which, offset=0.5):
        if which == "top":
            return (self.x + self.w * offset, self.y)
        if which == "bottom":
            return (self.x + self.w * offset, self.y + self.h)
        if which == "left":
            return (self.x, self.y + self.h * offset)
        return (self.x + self.w, self.y + self.h * offset)

    def draw(self, d):
        x, y, w = self.x, self.y, self.w
        d.rectangle([x, y, x + w, y + self.h], fill=BODY, outline=BLACK, width=2)
        d.rectangle([x, y, x + w, y + self.head_h], fill=HEAD, outline=BLACK, width=2)
        cy = y + 19
        if self.stereotype:
            d.text((x + w / 2, y + 17), f"«{self.stereotype}»", font=FS, fill=BLACK, anchor="mm")
            cy = y + 39
        d.text((x + w / 2, cy), self.name, font=FB if not self.stereotype else font("arialbd.ttf", 20),
               fill=BLACK, anchor="mm")
        ay = y + self.head_h
        d.line([x, ay + self.attr_h, x + w, ay + self.attr_h], fill=BLACK, width=2)
        for i, a in enumerate(self.attrs):
            d.text((x + 10, ay + 8 + i * 26), a, font=FM, fill=BLACK)
        my = ay + self.attr_h
        for i, m in enumerate(self.methods):
            italic = self.stereotype == "abstract" and m.endswith("{abstract}")
            d.text((x + 10, my + 8 + i * 26), m.replace(" {abstract}", ""),
                   font=font("consolai.ttf", 17) if italic else FM, fill=BLACK)


def unit(p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    n = math.hypot(dx, dy) or 1
    return dx / n, dy / n


def polyline(d, pts, dashed=False, width=2):
    for a, b in zip(pts, pts[1:]):
        if not dashed:
            d.line([a, b], fill=BLACK, width=width)
            continue
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        ux, uy = unit(a, b)
        t = 0
        while t < length:
            e = min(t + 9, length)
            d.line([(a[0] + ux * t, a[1] + uy * t), (a[0] + ux * e, a[1] + uy * e)],
                   fill=BLACK, width=width)
            t += 15


def marker(d, tip, frm, kind):
    """Малює маркер у точці tip; frm — сусідня точка лінії."""
    ux, uy = unit(frm, tip)          # напрям до tip
    nx, ny = -uy, ux
    if kind in ("diamond_open", "diamond_filled"):
        L, Wd = 34, 11
        pts = [tip, (tip[0] - ux * L / 2 + nx * Wd, tip[1] - uy * L / 2 + ny * Wd),
               (tip[0] - ux * L, tip[1] - uy * L),
               (tip[0] - ux * L / 2 - nx * Wd, tip[1] - uy * L / 2 - ny * Wd)]
        d.polygon(pts, fill=BLACK if kind == "diamond_filled" else WHITE, outline=BLACK)
        d.line(pts + [pts[0]], fill=BLACK, width=2)
    elif kind == "triangle_open":
        L, Wd = 26, 14
        pts = [tip, (tip[0] - ux * L + nx * Wd, tip[1] - uy * L + ny * Wd),
               (tip[0] - ux * L - nx * Wd, tip[1] - uy * L - ny * Wd)]
        d.polygon(pts, fill=WHITE, outline=BLACK)
        d.line(pts + [pts[0]], fill=BLACK, width=2)
    elif kind == "arrow_open":
        L, Wd = 20, 9
        a = (tip[0] - ux * L + nx * Wd, tip[1] - uy * L + ny * Wd)
        b = (tip[0] - ux * L - nx * Wd, tip[1] - uy * L - ny * Wd)
        d.line([a, tip, b], fill=BLACK, width=2)


def label(d, pos, text, font_=FS, anchor="mm", bg=WHITE):
    l, t, r, b = d.textbbox(pos, text, font=font_, anchor=anchor)
    d.rectangle([l - 3, t - 1, r + 3, b + 1], fill=bg)
    d.text(pos, text, font=font_, fill=BLACK, anchor=anchor)


def draw_class_diagram(path):
    img = Image.new("RGB", (1760, 1090), WHITE)
    d = ImageDraw.Draw(img)
    d.text((880, 28), "Задача 11.2 — діаграма класів (Customer / Order / Payment)",
           font=font("arialbd.ttf", 26), fill=BLACK, anchor="mm")

    customer = Box(60, 130, 330, "Customer", ["+name", "+orders: list"],
                   ["+__init__(name)"])
    order = Box(600, 130, 440, "Order", ["+customer: Customer", "-_lines: list"],
                ["+add(product, qty)", "+pay(payment: Payment)"])
    line = Box(1290, 130, 380, "OrderLine", ["+product: Product", "+qty: int"],
               ["+cost()"])
    product = Box(1290, 520, 380, "Product", ["+name", "-_price"],
                  ["+__init__(name, price)"])
    payment = Box(600, 520, 440, "Payment", [],
                  ["+charge(amount) {abstract}"], stereotype="abstract")
    card = Box(330, 800, 330, "CardPayment", [], ["+charge(amount)"])
    cash = Box(980, 800, 330, "CashPayment", [], ["+charge(amount)"])
    boxes = [customer, order, line, product, payment, card, cash]

    # Customer o-- Order (агрегація: замовлення живуть у списку клієнта)
    p1, p2 = customer.side("right", 0.3), order.side("left", 0.3)
    polyline(d, [p1, p2])
    marker(d, p1, p2, "diamond_open")
    label(d, (p1[0] + 48, p1[1] - 16), "1")
    label(d, (p2[0] - 16, p2[1] - 16), "*")
    label(d, ((p1[0] + p2[0]) / 2 + 18, p1[1] + 14), "orders")

    # Order *-- OrderLine (композиція: Order сам створює рядки)
    p1, p2 = order.side("right", 0.3), line.side("left", 0.3)
    polyline(d, [p1, p2])
    marker(d, p1, p2, "diamond_filled")
    label(d, (p1[0] + 48, p1[1] - 16), "1")
    label(d, (p2[0] - 16, p2[1] - 16), "*")
    label(d, ((p1[0] + p2[0]) / 2 + 10, p1[1] + 14), "_lines")

    # OrderLine --> Product (асоціація)
    p1, p2 = line.side("bottom"), product.side("top")
    polyline(d, [p1, p2])
    marker(d, p2, p1, "arrow_open")
    label(d, (p1[0] + 18, p1[1] + 20), "*")
    label(d, (p2[0] + 18, p2[1] - 22), "1")
    label(d, (p1[0] + 55, (p1[1] + p2[1]) / 2), "product")

    # Order ..> Payment (залежність: параметр pay)
    p1, p2 = order.side("bottom", 0.5), payment.side("top", 0.5)
    polyline(d, [p1, p2], dashed=True)
    marker(d, p2, p1, "arrow_open")
    label(d, (p1[0] + 55, (p1[1] + p2[1]) / 2), "«use»")

    # Customer <- Order.customer (зворотне посилання, асоціація)
    p1, p2 = order.side("left", 0.8), customer.side("right", 0.8)
    polyline(d, [p1, p2])
    marker(d, p2, p1, "arrow_open")
    label(d, ((p1[0] + p2[0]) / 2, p1[1] + 14), "customer")
    label(d, (p2[0] + 16, p2[1] - 16), "1")
    label(d, (p1[0] - 16, p1[1] - 16), "*")

    # Успадкування: CardPayment/CashPayment --|> Payment
    tip = payment.side("bottom", 0.5)
    mid_y = (tip[1] + card.y) / 2 + 20
    c1, c2 = card.side("top"), cash.side("top")
    polyline(d, [(tip[0], tip[1] + 26), (tip[0], mid_y)])
    polyline(d, [(c1[0], mid_y), (c2[0], mid_y)])
    polyline(d, [c1, (c1[0], mid_y)])
    polyline(d, [c2, (c2[0], mid_y)])
    marker(d, tip, (tip[0], tip[1] + 60), "triangle_open")

    for b in boxes:
        b.draw(d)
    # відновлюємо маркери, що перекрились рамками (малюємо поверх)
    legend_y = 1000
    d.rectangle([40, legend_y - 20, 1720, legend_y + 60], outline=(150, 150, 150), width=1)
    items = [("diamond_open", "агрегація (o--)"), ("diamond_filled", "композиція (*--)"),
             ("arrow_open", "асоціація (-->)"), ("arrow_open_dash", "залежність (..>)"),
             ("triangle_open", "успадкування (--|>)")]
    lx = 60
    for kind, text in items:
        a, b = (lx, legend_y + 20), (lx + 90, legend_y + 20)
        dashed = kind.endswith("_dash")
        polyline(d, [a, b], dashed=dashed)
        marker(d, a if kind.startswith("diamond") else b,
               b if kind.startswith("diamond") else a, kind.replace("_dash", ""))
        d.text((lx + 105, legend_y + 20), text, font=F, fill=BLACK, anchor="lm")
        lx += 340
    img.save(path)


# ----------------------------------------------------------- послідовність
def arrow(d, a, b, text, dashed=False, y=0, text_dy=-12):
    polyline(d, [a, b], dashed=dashed)
    marker(d, b, a, "arrow_open")
    label(d, ((a[0] + b[0]) / 2, a[1] + text_dy), text, font_=F, bg=WHITE)


def draw_sequence_diagram(path):
    W, H = 1700, 1180
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.text((W / 2, 30), "Задача 11.3 — діаграма послідовності: «Користувач оформлює замовлення»",
           font=font("arialbd.ttf", 26), fill=BLACK, anchor="mm")
    names = ["User", "OrderService", "Repository", "PaymentGateway", "Notifier"]
    xs = {n: 170 + i * 340 for i, n in enumerate(names)}
    top, bottom = 80, H - 40
    for n in names:
        x = xs[n]
        d.rectangle([x - 90, top, x + 90, top + 46], fill=HEAD, outline=BLACK, width=2)
        d.text((x, top + 23), n, font=FB, fill=BLACK, anchor="mm")
        polyline(d, [(x, top + 46), (x, bottom)], dashed=True, width=1)

    def activation(n, y1, y2):
        d.rectangle([xs[n] - 9, y1, xs[n] + 9, y2], fill=(235, 240, 250), outline=BLACK, width=2)

    activation("User", 170, 1060)
    activation("OrderService", 180, 1050)
    activation("Repository", 250, 300)
    activation("PaymentGateway", 350, 420)
    activation("Notifier", 560, 610)
    activation("Repository", 830, 880)

    ox, rx, gx, nx_, ux = (xs["OrderService"], xs["Repository"], xs["PaymentGateway"],
                           xs["Notifier"], xs["User"])
    arrow(d, (ux + 9, 180), (ox - 9, 180), "1: place(order)", text_dy=-14)
    arrow(d, (ox + 9, 250), (rx - 9, 250), "2: save(order)", text_dy=-14)
    arrow(d, (rx - 9, 300), (ox + 9, 300), "saved", dashed=True, text_dy=-14)
    arrow(d, (ox + 9, 350), (gx - 9, 350), "3: charge(order.total)", text_dy=-14)
    arrow(d, (gx - 9, 420), (ox + 9, 420), "result (ok / declined)", dashed=True, text_dy=-14)

    # блок alt
    ax1, ax2, ay1, ay2, split = 90, 1560, 470, 1010, 740
    d.rectangle([ax1, ay1, ax2, ay2], outline=BLACK, width=2)
    d.polygon([(ax1, ay1), (ax1 + 70, ay1), (ax1 + 70, ay1 + 18), (ax1 + 56, ay1 + 32),
               (ax1, ay1 + 32)], fill=(230, 230, 230), outline=BLACK)
    d.text((ax1 + 30, ay1 + 16), "alt", font=FB, fill=BLACK, anchor="mm")
    d.text((205, ay1 + 16), "[оплата успішна]", font=FI, fill=BLACK, anchor="lm")
    arrow(d, (ox + 9, 560), (nx_ - 9, 560), "4: send(confirmation)", text_dy=-14)
    arrow(d, (nx_ - 9, 610), (ox + 9, 610), "sent", dashed=True, text_dy=-14)
    arrow(d, (ox - 9, 680), (ux + 9, 680), "order confirmed", dashed=True, text_dy=-14)
    polyline(d, [(ax1, split), (ax2, split)], dashed=True)
    d.text((205, split + 16), "[оплата відхилена]", font=FI, fill=BLACK, anchor="lm")
    arrow(d, (ox + 9, 830), (rx - 9, 830), "5: cancel(order)", text_dy=-14)
    arrow(d, (rx - 9, 880), (ox + 9, 880), "cancelled", dashed=True, text_dy=-14)
    arrow(d, (ox - 9, 950), (ux + 9, 950), "PaymentDeclined", dashed=True, text_dy=-14)
    img.save(path)


if __name__ == "__main__":
    draw_class_diagram(os.path.join(HERE, "diagram_11_2.png"))
    draw_sequence_diagram(os.path.join(HERE, "diagram_11_3.png"))
    for n in ("diagram_11_2.png", "diagram_11_3.png"):
        print(n, os.path.getsize(os.path.join(HERE, n)), "bytes")
