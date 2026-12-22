import random
import flet as ft


def main(page: ft.Page):
    page.title = "Forest Life RPG"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 18
    page.bgcolor = "#0B1911"  # Глубокий ночной лес
    page.scroll = ft.ScrollMode.AUTO

    # Начальные характеристики героя
    default_stats = {
        "level": 1,
        "xp": 0,
        "xp_to_next": 150,
        "coins": 0,
        "rank": "Лесной Странник",
        "title": "Без титула",
        "roblox_coupons": 0,
    }

    # Загрузка из памяти телефона / браузера (client_storage)
    saved = page.client_storage.get("forest_rpg_save")
    if isinstance(saved, dict):
        stats = default_stats.copy()
        stats.update(saved)
    else:
        stats = default_stats.copy()

    def save_progress():
        page.client_storage.set("forest_rpg_save", stats)

    # Смешные звания из сундука
    funny_titles = [
        "Повелитель тапок и Wi-Fi",
        "Гроза немытой посуды",
        "Батя всех криперов",
        "Бешеный пельмень",
        "Кибер-лесник 80-го уровня",
        "Мастер отжиманий от дивана",
        "Легенда перемены",
        "Повелитель лесных шишек",
    ]

    # Элементы интерфейса (Лесная палитра)
    rank_text = ft.Text(
        f"🌲 Ранг: {stats['rank']}", size=15, color="#81C784"
    )
    title_text = ft.Text(
        f"👑 Титул: {stats['title']}", size=14, italic=True, color="#FFD54F"
    )
    level_text = ft.Text(
        f"УРОВЕНЬ {stats['level']}",
        size=30,
        weight=ft.FontWeight.BOLD,
        color="#E8F5E9",
    )
    xp_bar = ft.ProgressBar(
        value=stats["xp"] / stats["xp_to_next"],
        color="#00E676",
        bgcolor="#1B3B2B",
        height=12,
    )
    xp_label = ft.Text(
        f"Опыт (XP): {stats['xp']} / {stats['xp_to_next']}",
        size=13,
        color="#A5D6A7",
    )
    coins_text = ft.Text(
        f"🪙 Золотые шишки: {stats['coins']}",
        size=19,
        weight=ft.FontWeight.BOLD,
        color="#FFD740",
    )
    coupons_text = ft.Text(
        f"🎟️ Купоны на 1 час Roblox: {stats['roblox_coupons']} шт.",
        size=15,
        weight=ft.FontWeight.BOLD,
        color="#40C4FF",
    )

    event_log = ft.Text(
        "Добро пожаловать в лес, герой! Выбирай квест.",
        size=14,
        weight=ft.FontWeight.W_500,
        color="#B9F6CA",
    )

    # Поле ввода для отжиманий
    pushups_input = ft.TextField(
        label="Сколько отжался?",
        width=180,
        keyboard_type=ft.KeyboardType.NUMBER,
        border_color="#4CAF50",
        text_size=14,
    )

    def update_ui():
        # Проверка повышения уровня
        while stats["xp"] >= stats["xp_to_next"]:
            stats["level"] += 1
            stats["xp"] -= stats["xp_to_next"]
            stats["xp_to_next"] = int(stats["xp_to_next"] * 1.25)
            if stats["level"] >= 3:
                stats["rank"] = "Следопыт Чащи"
            if stats["level"] >= 6:
                stats["rank"] = "Страж Древнего Леса"
            if stats["level"] >= 10:
                stats["rank"] = "Повелитель Стихий"

        # Защита от отрицательного XP и монет
        if stats["xp"] < 0:
            stats["xp"] = 0
        if stats["coins"] < 0:
            stats["coins"] = 0

        level_text.value = f"УРОВЕНЬ {stats['level']}"
        rank_text.value = f"🌲 Ранг: {stats['rank']}"
        title_text.value = f"👑 Титул: {stats['title']}"
        xp_bar.value = stats["xp"] / stats["xp_to_next"]
        xp_label.value = f"Опыт (XP): {stats['xp']} / {stats['xp_to_next']}"
        coins_text.value = f"🪙 Золотые шишки: {stats['coins']}"
        coupons_text.value = f"🎟️ Купоны на 1 час Roblox: {stats['roblox_coupons']} шт."
        save_progress()
        page.update()

    # Обработка отжиманий
    def do_pushups(e):
        val = pushups_input.value.strip()
        if not val.isdigit() or int(val) <= 0:
            event_log.value = "⚠️ Введи нормальное число отжиманий!"
            event_log.color = "#FF8A80"
            page.update()
            return

        count = int(val)
        xp_gain = count * 2
        coins_gain = count * 1
        stats["xp"] += xp_gain
        stats["coins"] += coins_gain
        pushups_input.value = ""
        event_log.color = "#B9F6CA"
        event_log.value = (
            f"💪 Мощно! {count} отжиманий -> +{xp_gain} XP и +{coins_gain} шишек!"
        )
        update_ui()

    # Обработка оценок в школе
    def add_grade(grade):
        if grade == 5:
            stats["xp"] += 100
            stats["coins"] += 80
            event_log.color = "#B9F6CA"
            event_log.value = "🔥 ПЯТЕРКА! Легендарно! +100 XP и +80 шишек!"
        elif grade == 4:
            stats["xp"] += 50
            stats["coins"] += 40
            event_log.color = "#B9F6CA"
            event_log.value = "👍 Четверка — хороший улов! +50 XP и +40 шишек."
        elif grade == 3:
            event_log.color = "#FFE082"
            event_log.value = "😐 Тройка... Ни опыта, ни шишек. Идем дальше."
        elif grade == 2:
            stats["xp"] -= 60
            stats["coins"] -= 40
            event_log.color = "#FF8A80"
            event_log.value = "💀 ДВОЙКА! Засада в лесу: -60 XP и -40 шишек!"
        update_ui()

    # Обычные квесты
    def complete_quest(xp_reward, coin_reward, quest_name):
        stats["xp"] += xp_reward
        stats["coins"] += coin_reward
        event_log.color = "#B9F6CA"
        event_log.value = (
            f"✅ Квест «{quest_name}» выполнен! +{xp_reward} XP, +{coin_reward} шишек."
        )
        update_ui()

    # Открытие сундука
    def open_chest(e):
        if stats["coins"] < 100:
            need = 100 - stats["coins"]
            event_log.color = "#FF8A80"
            event_log.value = f"❌ Мало шишек для сундука! Нужно еще {need}."
            page.update()
            return

        stats["coins"] -= 100
        roll = random.choice(["xp", "roblox", "title"])

        if roll == "xp":
            bonus_xp = random.randint(25, 150)
            stats["xp"] += bonus_xp
            event_log.color = "#69F0AE"
            event_log.value = f"✨ ИЗ СУНДУКА: Эликсир мудрости! +{bonus_xp} XP!"
        elif roll == "roblox":
            stats["roblox_coupons"] += 1
            event_log.color = "#40C4FF"
            event_log.value = (
                "🎮 ДЖЕКПОТ ИЗ СУНДУКА: Купон на 1 ЧАС ИГРЫ В ROBLOX добавлен в рюкзак!"
            )
        elif roll == "title":
            new_title = random.choice(funny_titles)
            stats["title"] = new_title
            event_log.color = "#FFD740"
            event_log.value = (
                f"👑 ИЗ СУНДУКА: Тебе присвоено новое звание — «{new_title}»!"
            )

        update_ui()

    # Активация купона на Roblox из рюкзака
    def use_roblox_coupon(e):
        if stats["roblox_coupons"] <= 0:
            event_log.color = "#FF8A80"
            event_log.value = "🎒 В рюкзаке пока нет купонов на Roblox. Открывай сундуки!"
            page.update()
            return

        stats["roblox_coupons"] -= 1
        event_log.color = "#40C4FF"
        event_log.value = (
            "🚀 КУПОН АКТИВИРОВАН! Покажи этот экран родителям — у тебя есть 1 час в Roblox!"
        )
        update_ui()

    # Сборка интерфейса
    page.add(
        ft.Column(
            [
                # Карточка героя
                ft.Container(
                    content=ft.Column(
                        [
                            rank_text,
                            title_text,
                            level_text,
                            xp_bar,
                            xp_label,
                            ft.Divider(height=6, color="transparent"),
                            coins_text,
                        ],
                        spacing=4,
                    ),
                    padding=16,
                    bgcolor="#162C20",
                    border=ft.Border.all(1, "#2E7D32"),
                    border_radius=15,
                ),
                # Лог событий (экран уведомлений)
                ft.Container(
                    content=event_log,
                    padding=12,
                    bgcolor="#102419",
                    border_radius=10,
                ),
                # Блок 1: Отжимания
                ft.Text(
                    "💪 ТРЕНИРОВКА (2 XP и 1 шишка за раз):",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color="#A5D6A7",
                ),
                ft.Row(
                    [
                        pushups_input,
                        ft.Button(
                            "Записать!",
                            on_click=do_pushups,
                            bgcolor="#2E7D32",
                            color="white",
                            height=48,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                # Блок 2: Оценки в школе
                ft.Text(
                    "🎓 ШКОЛЬНЫЙ ДНЕВНИК:",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color="#A5D6A7",
                ),
                ft.Row(
                    [
                        ft.Button(
                            "2 💀",
                            on_click=lambda _: add_grade(2),
                            bgcolor="#B71C1C",
                            color="white",
                            width=75,
                        ),
                        ft.Button(
                            "3 😐",
                            on_click=lambda _: add_grade(3),
                            bgcolor="#455A64",
                            color="white",
                            width=75,
                        ),
                        ft.Button(
                            "4 👍",
                            on_click=lambda _: add_grade(4),
                            bgcolor="#1B5E20",
                            color="white",
                            width=75,
                        ),
                        ft.Button(
                            "5 🔥",
                            on_click=lambda _: add_grade(5),
                            bgcolor="#F57F17",
                            color="black",
                            width=75,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                # Блок 3: Бытовые и спортивные квесты
                ft.Text(
                    "⚔️ КВЕСТЫ ДНЯ:",
                    size=15,
                    weight=ft.FontWeight.BOLD,
                    color="#A5D6A7",
                ),
                ft.Button(
                    "🍽️ Помыть посуду (+75 XP | +50 🪙)",
                    on_click=lambda _: complete_quest(75, 50, "Помыть посуду"),
                    bgcolor="#1E3F2D",
                    color="#E8F5E9",
                    width=370,
                    height=45,
                ),
                ft.Button(
                    "🏋️ Тренировка TERFIT (+150 XP | +100 🪙)",
                    on_click=lambda _: complete_quest(150, 100, "TERFIT"),
                    bgcolor="#1E3F2D",
                    color="#E8F5E9",
                    width=370,
                    height=45,
                ),
                ft.Divider(height=6, color="transparent"),
                # Сундук
                ft.Button(
                    "🧰 ОТКРЫТЬ ЛЕСНОЙ СУНДУК (100 🪙)",
                    on_click=open_chest,
                    bgcolor="#FFB300",
                    color="black",
                    width=370,
                    height=52,
                ),
                # Рюкзак с купонами
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(
                                "🎒 ТВОЙ РЮКЗАК:",
                                size=15,
                                weight=ft.FontWeight.BOLD,
                                color="#80D8FF",
                            ),
                            coupons_text,
                            ft.Button(
                                "🎮 Использовать купон на Roblox",
                                on_click=use_roblox_coupon,
                                bgcolor="#0277BD",
                                color="white",
                                width=340,
                                height=42,
                            ),
                        ],
                        spacing=8,
                    ),
                    padding=14,
                    bgcolor="#0D2636",
                    border=ft.Border.all(1, "#0288D1"),
                    border_radius=12,
                ),
            ],
            spacing=12,
        )
    )


if __name__ == "__main__":
    ft.run(main)
