import re
from concurrent.futures import ThreadPoolExecutor

from aiogram import Router, filters, types
from aiogram.enums import ParseMode
from cachetools import TTLCache

from bot.handlers.asilo_getter import get_asylum_options, get_full_information

router = Router(name="main")

cache = TTLCache(maxsize=262144, ttl=60)

text = """
Бот позволяет найти тебе нужный провинциальный отдел полиции,\n чтобы узнать какой вид получения ситы там есть.\n
Для начала работы нажми на кнопку 'Список провинций'
"""


class ProvinceMapper(object):
    A_CORUÑA = "/icpplus/citar?p=15&locale=es"
    ALBACETE = "/icpplus/citar?p=2&locale=es"
    ALICANTE = "/icpco/citar?p=3&locale=es"
    ALMERÍA = "/icpplus/citar?p=4&locale=es"
    ARABA = "/icpplus/citar?p=1&locale=es"
    ASTURIAS = "/icpplus/citar?p=33&locale=es"
    ÁVILA = "/icpplus/citar?p=5&locale=es"
    BADAJOZ = "/icpplus/citar?p=6&locale=es"
    BARCELONA = "/icpplustieb/citar?p=8&locale=es"
    BIZKAIA = "/icpplus/citar?p=48&locale=es"
    BURGOS = "/icpplus/citar?p=9&locale=es"
    CÁCERES = "/icpplus/citar?p=10&locale=es"
    CÁDIZ = "/icpplus/citar?p=11&locale=es"
    CANTABRIA = "/icpplus/citar?p=39&locale=es"
    CASTELLÓN = "/icpplus/citar?p=12&locale=es"
    CEUTA = "/icpplus/citar?p=51&locale=es"
    CIUDAD_REAL = "/icpplus/citar?p=13&locale=es"
    CÓRDOBA = "/icpplus/citar?p=14&locale=es"
    CUENCA = "/icpplus/citar?p=16&locale=es"
    GIPUZKOA = "/icpplus/citar?p=20&locale=es"
    GIRONA = "/icpplus/citar?p=17&locale=es"
    GRANADA = "/icpplus/citar?p=18&locale=es"
    GUADALAJARA = "/icpplus/citar?p=19&locale=es"
    HUELVA = "/icpplus/citar?p=21&locale=es"
    HUESCA = "/icpplus/citar?p=22&locale=es"
    ILLES_BALEARS = "/icpco/citar?p=7&locale=es"
    JAÉN = "/icpplus/citar?p=23&locale=es"
    LA_RIOJA = "/icpplus/citar?p=26&locale=es"
    LAS_PALMAS = "/icpco/citar?p=35&locale=es"
    LEÓN = "/icpplus/citar?p=24&locale=es"
    LLEIDA = "/icpplus/citar?p=25&locale=es"
    LUGO = "/icpplus/citar?p=27&locale=es"
    MADRID = "/icpplustiem/citar?p=28&locale=es"
    MÁLAGA = "/icpco/citar?p=29&locale=es"
    MELILLA = "/icpplus/citar?p=52&locale=es"
    MURCIA = "/icpplus/citar?p=30&locale=es"
    NAVARRA = "/icpplus/citar?p=31&locale=es"
    OURENSE = "/icpplus/citar?p=32&locale=es"
    PALENCIA = "/icpplus/citar?p=34&locale=es"
    PONTEVEDRA = "/icpplus/citar?p=36&locale=es"
    SALAMANCA = "/icpplus/citar?p=37&locale=es"
    S_CRUZ_TENERIFE = "/icpco/citar?p=38&locale=es"
    SEGOVIA = "/icpplus/citar?p=40&locale=es"
    SEVILLA = "/icpplus/citar?p=41&locale=es"
    SORIA = "/icpplus/citar?p=42&locale=es"
    TARRAGONA = "/icpplus/citar?p=43&locale=es"
    TERUEL = "/icpplus/citar?p=44&locale=es"
    TOLEDO = "/icpplus/citar?p=45&locale=es"
    VALENCIA = "/icpplus/citar?p=46&locale=es"
    VALLADOLID = "/icpplus/citar?p=47&locale=es"
    ZAMORA = "/icpplus/citar?p=49&locale=es"
    ZARAGOZA = "/icpplus/citar?p=50&locale=es"


_executor = ThreadPoolExecutor(max_workers=3)


async def get_cached_data():
    cached_data = cache.get("cached_data")
    if cached_data is None:
        options = await get_asylum_options()
        raw_data = get_full_information(options)
        cache["cached_data"] = raw_data
        return raw_data
    else:
        return cached_data


def create_lvl1_kb():
    inline_kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text="Список провинций", callback_data="provinces"
                ),
                # types.InlineKeyboardButton(text="Задонатить на чай", pay=True),
            ]
        ]
    )
    return inline_kb


def create_lvl2_kb(provinces: list) -> list[list[types.InlineKeyboardButton]]:
    chunk_size = 3
    inline_kb = []

    provinces = sorted(provinces)

    for i in range(0, len(provinces), chunk_size):
        tmp = []
        for p in provinces[i : i + chunk_size]:
            tmp.append(types.InlineKeyboardButton(text=p, callback_data=f"action_{p}"))

        inline_kb.append(tmp)

    return inline_kb


@router.message(
    filters.Command(commands=["start", "help"], prefix="!/", ignore_case=False)
)
async def command_start_handler(message: types.Message) -> None:
    await message.answer(
        text=text,
        reply_markup=create_lvl1_kb(),
    )


@router.callback_query(lambda msg: isinstance(msg, types.CallbackQuery))
async def list_of_provinces(callback_query: types.CallbackQuery):
    match_ = re.match(r"^action_(\w+|\w+\s\w+)$", callback_query.data)

    kb = None

    if "provinces" == callback_query.data or callback_query.data == "back1":
        raw_data = await get_cached_data()
        provinces = [data["province"] for data in raw_data]
        inline_kb = create_lvl2_kb(provinces=provinces)
        inline_kb.append(
            [types.InlineKeyboardButton(text="<- Назад", callback_data="back")]
        )
        kb = types.InlineKeyboardMarkup(inline_keyboard=inline_kb)

        await callback_query.message.edit_text(
            text="Список провинций",
            reply_markup=kb,
        )

    elif "back" == callback_query.data:
        await callback_query.message.edit_text(
            text=text,
            reply_markup=create_lvl1_kb(),
        )

    elif match_:
        province_name = match_.group(1)
        raw_data = await get_cached_data()

        for item in raw_data:
            if item["province"] == province_name:
                markup_message = f"Провинция: <b>{province_name}</b>\n"

                for key, value in item["options"].items():
                    if key == "internet":
                        province_key = callback_query.data.replace("action_", "")
                        province = ProvinceMapper.__dict__.get(province_key, None)
                        province_url = (
                            f"https://icp.administracionelectronica.gob.es{province}"
                            if province
                            else None
                        )

                        print(f"Province URL: {province_url}")  # Debugging line

                        markup_item = f"<b>{key.capitalize().replace('_', ' ')}:</b> <a href='{province_url}'>Открыть сайт extranjeria</a>\n"
                    elif key == "correo_electrónico":
                        markup_item = f"<b>{key.capitalize().replace('_', ' ')}:</b> <a href='mailto:{value}'>{value}</a>\n"
                    else:
                        markup_item = (
                            f"<b>{key.capitalize().replace('_', ' ')}:</b> {value}\n"
                        )

                    markup_message += markup_item

                await callback_query.message.edit_text(
                    text=markup_message,
                    parse_mode=ParseMode.HTML,
                    reply_markup=types.InlineKeyboardMarkup(
                        inline_keyboard=[
                            [
                                types.InlineKeyboardButton(
                                    text="<- Назад", callback_data="back1"
                                )
                            ]
                        ]
                    ),
                )


@router.message()
async def unknown_message_handler(message: types.Message) -> None:
    await message.answer(
        text="Я не понимаю, что ты имеешь в виду. Напиши /start или /help, чтобы узнать, что я умею."
    )
