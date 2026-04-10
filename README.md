# 🤖 Tirex Bypass Bot

Discord bot bypass shortlink sử dụng [Tirex API](https://tirex-api.vercel.app).

Hỗ trợ: **Workink**, **Linkvertise**

---

## ⚙️ Cài đặt

### 1. Cài Python packages
```bash
pip install -r requirements.txt
```

### 2. Tạo file `.env`
Sao chép file `.env.example` thành `.env`:
```bash
cp .env.example .env
```
Sau đó điền **Discord Bot Token** vào:
```
DISCORD_TOKEN=token_của_bạn_ở_đây
```

> Lấy token tại: https://discord.com/developers/applications

### 3. Chạy bot
```bash
python bot.py
```

---

## 🚀 Cách dùng

| Lệnh | Mô tả |
|------|-------|
| `/bypass <url>` | Slash command (khuyến nghị) |
| `!bypass <url>` | Prefix command |

### Ví dụ:
```
/bypass https://work.ink/abc123
!bypass https://linkvertise.com/abc/xyz
```

---

## 📦 Cấu trúc
```
tirex-bot/
├── bot.py           # File chính
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚠️ Lưu ý
- API này chạy trên VPS miễn phí nên **có thể bị offline** bất cứ lúc nào.
- Chỉ hỗ trợ **Workink** và **Linkvertise**.
