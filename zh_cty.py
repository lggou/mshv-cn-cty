# -*- coding: utf-8 -*-
"""Generate a Chinese-named cty.dat for MSHV.

Only the first field (DXCC entity name) is translated. All other fields
(prefixes, continent, coordinates, time zone, etc.) are copied byte-for-byte,
so callsign lookup behaviour is unchanged.
"""
import io
import os
import re
import sys

SRC = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "MSHV_2767", "MSHV_2767", "bin", "settings", "database", "cty.dat",
)
DST = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "MSHV_2767", "MSHV_2767", "bin", "settings", "database", "cty_zh.dat",
)

NAMES = {
    "Sov Mil Order of Malta": "\u9a6c\u8033\u4ed6\u4e3b\u6743\u519b\u4e8b\u6559\u56e2",
    "Spratly Islands": "\u5357\u6c99\u7fa4\u5c9b",
    "Monaco": "\u6469\u7eb3\u54e5",
    "Agalega & St. Brandon": "\u963f\u52a0\u83b1\u52a0\u548c\u5723\u5e03\u5170\u767b\u7fa4\u5c9b",
    "Mauritius": "\u6bdb\u91cc\u6c42\u65af",
    "Rodriguez Island": "\u7f57\u5fb7\u91cc\u683c\u65af\u5c9b",
    "Equatorial Guinea": "\u8d64\u9053\u51e0\u5185\u4e9a",
    "Annobon Island": "\u5b89\u8bfa\u672c\u5c9b",
    "Fiji": "\u8d5d\u6d4e",
    "Conway Reef": "\u5eb7\u97a6\u786a",
    "Rotuma Island": "\u7f57\u56fe\u9a6c\u5c9b",
    "Kingdom of Eswatini": "\u65af\u5a01\u5170\u738b\u56fd",
    "Tunisia": "\u7a81\u5c3c\u65af",
    "Vietnam": "\u8d8a\u5357",
    "Guinea": "\u51e0\u5185\u4e9a",
    "Bouvet": "\u5e03\u97e6\u5c9b",
    "Peter 1 Island": "\u5f7c\u5f97\u4e00\u4e16\u5c9b",
    "Azerbaijan": "\u963f\u585e\u62fc\u8d5d",
    "Georgia": "\u683c\u9c81\u5409\u4e9a",
    "Montenegro": "\u9ed1\u5c71",
    "Sri Lanka": "\u65af\u91cc\u5170\u5361",
    "ITU HQ": "\u56fd\u9645\u7535\u8054\u603b\u90e8",
    "United Nations HQ": "\u8054\u5408\u56fd\u603b\u90e8",
    "Vienna Intl Ctr": "\u7ef4\u4e5f\u7eb3\u56fd\u9645\u4e2d\u5fc3",
    "Timor - Leste": "\u4e1c\u5e1d\u6c0b",
    "Israel": "\u4ee5\u8272\u5217",
    "Libya": "\u5229\u6bd4\u4e9a",
    "Cyprus": "\u585e\u6d77\u8fa7\u65af",
    "Tanzania": "\u5766\u6851\u5c3c\u4e9a",
    "Nigeria": "\u5c3c\u65e5\u5229\u4e9a",
    "Madagascar": "\u9a6c\u8fbe\u52a0\u65af\u52a0",
    "Mauritania": "\u6bdb\u91cc\u5854\u5c3c\u4e9a",
    "Niger": "\u5c3c\u65e5\u5c14",
    "Togo": "\u591a\u54e5",
    "Samoa": "\u8428\u6469\u4e9a",
    "Uganda": "\u4e4c\u5e72\u8fbe",
    "Kenya": "\u80af\u5c3c\u4e9a",
    "Senegal": "\u585e\u5185\u52a0\u5c14",
    "Jamaica": "\u7259\u4e70\u52a0",
    "Yemen": "\u4e5f\u95e8",
    "Lesotho": "\u83b1\u7d22\u6258",
    "Malawi": "\u9a6c\u62c9\u7ef4",
    "Algeria": "\u963f\u5c14\u53ca\u5229\u4e9a",
    "Barbados": "\u5df4\u5df4\u591a\u65af",
    "Maldives": "\u9a6c\u5c14\u4ee3\u592b",
    "Guyana": "\u572d\u4e9a\u90a3",
    "Croatia": "\u514b\u7f57\u5730\u4e9a",
    "Ghana": "\u52a0\u7eb3",
    "Malta": "\u9a6c\u8033\u4ed6",
    "Zambia": "\u8d5e\u6bd4\u4e9a",
    "Kuwait": "\u79d1\u5a01\u7279",
    "Sierra Leone": "\u585e\u62c9\u5229\u6620",
    "West Malaysia": "\u897f\u9a6c\u6765\u897f\u4e9a",
    "East Malaysia": "\u4e1c\u9a6c\u6765\u897f\u4e9a",
    "Nepal": "\u5c3c\u6cca1\u5c14",
    "Dem. Rep. of the Congo": "\u521a\u679c\u6c11\u4e3b\u5171\u548c\u56fd",
    "Burundi": "\u5e03\u9686\u8fea",
    "Singapore": "\u65b0\u52a0\u5761",
    "Rwanda": "\u5362\u65fa\u8fbe",
    "Trinidad & Tobago": "\u7279\u7acb\u5c3c\u8fbe\u548c\u591a\u5df4\u54e5",
    "Botswana": "\u535a\u8328\u74e6\u7eb3",
    "Tonga": "\u6c64\u52a0",
    "Oman": "\u963f\u66fc",
    "Bhutan": "\u4e0d\u4e39",
    "United Arab Emirates": "\u963f\u8054\u914b",
    "Qatar": "\u5361\u5854\u5c14",
    "Bahrain": "\u5df4\u6797",
    "Pakistan": "\u5df4\u57fa\u65af\u5766",
    "Scarborough Reef": "\u9ec4\u5ca9\u5c9b",
    "Taiwan": "\u4e2d\u56fd\u53f0\u6e7e",
    "Pratas Island": "\u4e1c\u6c99\u7fa4\u5c9b",
    "China": "\u4e2d\u56fd",
    "Nauru": "\u732a\u9c81",
    "Andorra": "\u5b89\u9053\u5c14",
    "The Gambia": "\u5c17\u6bd4\u4e9a",
    "Bahamas": "\u5df4\u54c8\u9a6c",
    "Mozambique": "\u83ab\u6851\u6bd4\u514b",
    "Chile": "\u667a\u5229",
    "San Felix & San Ambrosio": "\u5723\u8d39\u5229\u514b\u65af\u548c\u5723\u5b89\u5e03\u7f57\u897f\u5965\u7fa4\u5c9b",
    "Easter Island": "\u590d\u6d3b\u8282\u5c9b",
    "Juan Fernandez Islands": "\u80e1\u5b89\u8d39\u5c14\u5357\u5fb7\u65af\u7fa4\u5c9b",
    "Antarctica": "\u5357\u6781\u6d32",
    "Cuba": "\u53e4\u5df4",
    "Morocco": "\u6469\u6d1b\u54e5",
    "Bolivia": "\u73bb\u5229\u7ef4\u4e9a",
    "Portugal": "\u8461\u8404\u7259",
    "Madeira Islands": "\u9a6c\u5fb7\u62c9\u7fa4\u5c9b",
    "Azores": "\u4e9a\u901f\u5c14\u7fa4\u5c9b",
    "Uruguay": "\u4e4c\u62c9\u572d",
    "Sable Island": "\u8428\u5e03\u5c14\u5c9b",
    "St. Paul Island": "\u5723\u4fdd\u7f57\u5c9b",
    "Angola": "\u5b89\u54e5\u62c9",
    "Cape Verde": "\u4f5b\u5f97\u89d2",
    "Comoros": "\u79d1\u6469\u7f57",
    "Fed. Rep. of Germany": "\u5fb7\u56fd",
    "Philippines": "\u83f2\u5f8b\u5bbe",
    "Eritrea": "\u5c14\u7acb\u7279\u91cc\u4e9a",
    "Palestine": "\u5df4\u52d2\u65af\u5766",
    "North Cook Islands": "\u5317\u5e93\u514b\u7fa4\u5c9b",
    "South Cook Islands": "\u5357\u5e93\u514b\u7fa4\u5c9b",
    "Niue": "\u7ebd\u57c3",
    "Bosnia-Herzegovina": "\u6ce2\u9ed1",
    "Spain": "\u897f\u73ed\u7259",
    "Balearic Islands": "\u5df4\u5229\u963f\u91cc\u7fa4\u5c9b",
    "Canary Islands": "\u52a0\u90a3\u5229\u7fa4\u5c9b",
    "Ceuta & Melilla": "\u4f11\u8fbe\u548c\u6885\u5229\u5e0c\u4e9a",
    "Ireland": "\u7231\u5c14\u5170",
    "Armenia": "\u4e9a\u7f8e\u5c3c\u4e9a",
    "Liberia": "\u5229\u6bd4\u91cc\u4e9a",
    "Iran": "\u4f8a\u6717",
    "Moldova": "\u6469\u5c14\u591a\u74e6",
    "Estonia": "\u7231\u6c99\u5c3c\u4e9a",
    "Ethiopia": "\u57c3\u585e\u5c14\u6bd4\u4e9a",
    "Belarus": "\u767d\u4fc4\u7f57\u65af",
    "Kyrgyzstan": "\u5409\u5c14\u5409\u65af\u5766",
    "Tajikistan": "\u5854\u5409\u514b\u65af\u5766",
    "Turkmenistan": "\u571f\u5e93\u66fc\u65af\u5766",
    "France": "\u6cd5\u56fd",
    "Guadeloupe": "\u74dc\u5fb7\u7f57\u666e",
    "Mayotte": "\u9a6c\u7ea6\u7279",
    "St. Barthelemy": "\u5723\u5df4\u6cf0\u52d2\u7c73",
    "New Caledonia": "\u65b0\u5b89\u4e86\u5c3c\u4e9a",
    "Chesterfield Islands": "\u5207\u65af\u7279\u83f2\u5c14\u5fb7\u7fa4\u5c9b",
    "Martinique": "\u9a6c\u63d0\u5c3c\u514b",
    "French Polynesia": "\u6cd5\u5c5e\u6ce2\u5229\u5c3c\u897f\u4e9a",
    "Austral Islands": "\u5357\u65b9\u7fa4\u5c9b",
    "Clipperton Island": "\u514b\u5229\u4f2f\u987f\u5c9b",
    "Marquesas Islands": "\u9a6c\u514b\u8fb9\u8fbe\u65af\u7fa4\u5c9b",
    "St. Pierre & Miquelon": "\u5723\u76ae\u5c14\u548c\u5bc6\u514b\u9686",
    "Reunion Island": "\u7559\u5c3c\u6c46\u5c9b",
    "St. Martin": "\u5723\u9a6c\u4e01",
    "Glorioso Islands": "\u683c\u6d1b\u91cc\u5384\u65af\u7fa4\u5c9b",
    "Juan de Nova, Europa": "\u80e1\u5b89\u00b7\u5fb7\u8bfa\u74e6\u548c\u6b27\u7f57\u5df4\u5c9b",
    "Tromelin Island": "\u7279\u7f57\u83ab\u6797\u5c9b",
    "Crozet Island": "\u514b\u7f57\u6cfd\u7fa4\u5c9b",
    "Kerguelen Islands": "\u51ef\u5c14\u76d6\u5341\u5c9b",
    "Amsterdam & St. Paul Is.": "\u963f\u59c6\u65af\u7279\u4e39\u548c\u5723\u4fdd\u7f57\u7fa4\u5c9b",
    "Wallis & Futuna Islands": "\u74e6\u5229\u65af\u548c\u5bcc\u56fe\u7eb3\u7fa4\u5c9b",
    "French Guiana": "\u6cd5\u5c5e\u572d\u4e9a\u90a3",
    "England": "\u82f1\u683c\u5170",
    "Isle of Man": "\u9a6c\u6069\u5c9b",
    "Northern Ireland": "\u5317\u7231\u5c14\u5170",
    "Jersey": "\u6cfd\u897f\u5c9b",
    "Scotland": "\u82cf\u683c\u5170",
    "Shetland Islands": "\u8bbe\u5f97\u5170\u7fa4\u5c9b",
    "Guernsey": "\u6839\u897f\u5c9b",
    "Wales": "\u5a01\u5c14\u65af",
    "Solomon Islands": "\u6240\u7f57\u95e8\u7fa4\u5c9b",
    "Temotu Province": "\u7279\u83ab\u56fe\u7701",
    "Hungary": "\u5308\u7259\u5229",
    "Switzerland": "\u745e\u58eb",
    "Liechtenstein": "\u5217\u652f\u6566\u65af\u5766",
    "Ecuador": "\u5384\u74dc\u591a\u5c14",
    "Galapagos Islands": "\u52a0\u62c9\u5e15\u54e5\u65af\u7fa4\u5c9b",
    "Haiti": "\u6d77\u5730",
    "Dominican Republic": "\u591a\u6c11\u5c3c\u52a0",
    "Colombia": "\u54e5\u4f26\u6bd4\u4e9a",
    "San Andres & Providencia": "\u5723\u5b89\u5fb7\u70b9\u65af\u548c\u666e\u7f57\u7ef4\u8fbe\u5c3c\u4e9a",
    "Malpelo Island": "\u9a6c\u5c14\u4f2f\u6d1b\u5c9b",
    "Republic of Korea": "\u97e9\u56fd",
    "Panama": "\u5df4\u62ff\u9a6c",
    "Honduras": "\u6d2a\u90fd\u62c9\u65af",
    "Thailand": "\u6cf0\u56fd",
    "Vatican City": "\u68b5\u8482\u5188\u57ce",
    "Saudi Arabia": "\u6c99\u7279\u963f\u62c9\u4f2f",
    "Italy": "\u610f\u5927\u5229",
    "African Italy": "\u610f\u5c5e\u975e\u6d32",
    "Sardinia": "\u6492\u4e01\u5c9b",
    "Sicily": "\u897f\u897f\u91cc\u5c9b",
    "Djibouti": "\u5409\u5e03\u63d0",
    "Grenada": "\u683c\u6797\u7eb3\u8fbe",
    "Guinea-Bissau": "\u51e0\u5185\u4e9a\u6bd4\u7ecd",
    "St. Lucia": "\u5723\u4f23\u897f\u4e9a",
    "Dominica": "\u591a\u7c73\u5c3c\u514b",
    "St. Vincent": "\u5723\u6587\u68ae\u7279",
    "Japan": "\u65e5\u672c",
    "Minami Torishima": "\u5357\u9e1f\u5c9b",
    "Ogasawara": "\u5c0f\u7b28\u539f\u7fa4\u5c9b",
    "Mongolia": "\u8499\u53e4",
    "Svalbard": "\u65af\u74e6\u5c14\u5df4\u7fa4\u5c9b",
    "Bear Island": "\u718a\u5c9b",
    "Jan Mayen": "\u626c\u9a6c\u5ef6\u5c9b",
    "Jordan": "\u7ea6\u65e6",
    "United States": "\u7f8e\u56fd",
    "Guantanamo Bay": "\u5173\u5854\u90a3\u6469\u6e7e",
    "Mariana Islands": "\u9a6c\u91cc\u4e9a\u7eb3\u7fa4\u5c9b",
    "Baker & Howland Islands": "\u8d1d\u514b\u548c\u8c6a\u5170\u7fa4\u5c9b",
    "Guam": "\u5173\u5c9b",
    "Johnston Island": "\u7ea6\u7ff0\u65af\u987f\u5c9b",
    "Midway Island": "\u4e2d\u9014\u5c9b",
    "Palmyra & Jarvis Islands": "\u5df4\u5c14\u7c73\u62c9\u548c\u8d3e\u7ef4\u65af\u7fa4\u5c9b",
    "Hawaii": "\u590f\u5a01\u5f79",
    "Kure Island": "\u5e93\u96f7\u5c9b",
    "American Samoa": "\u7f8e\u5c5e\u8428\u6469\u4e9a",
    "Swains Island": "\u65af\u6c83\u6069\u5c9b",
    "Wake Island": "\u5a01\u514b\u5c9b",
    "Alaska": "\u963f\u62c9\u65af\u52a0",
    "Navassa Island": "\u7eb3\u74e6\u8428\u5c9b",
    "US Virgin Islands": "\u7f8e\u5c5e\u7ef4\u5c14\u4eac\u7fa4\u5c9b",
    "Puerto Rico": "\u6ce2\u591a\u91cc\u54e5",
    "Desecheo Island": "\u5fb7\u585e\u5207\u5965\u5c9b",
    "Norway": "\u632a\u5a01",
    "Argentina": "\u963f\u6839\u5ef7",
    "Luxembourg": "\u5362\u68ee\u5821",
    "Lithuania": "\u7acb\u9676\u5b9b",
    "Bulgaria": "\u4fdd\u52a0\u5229\u4e9a",
    "Peru": "\u79d8\u9c81",
    "Lebanon": "\u9ece\u5df4\u5ae9",
    "Austria": "\u5965\u5730\u5229",
    "Finland": "\u82ac\u5170",
    "Aland Islands": "\u5965\u5170\u7fa4\u5c9b",
    "Market Reef": "\u9a6c\u57c3\u7279\u786a",
    "Czech Republic": "\u6377\u514b",
    "Slovak Republic": "\u65af\u6d1b\u4f10\u514b",
    "Belgium": "\u6bd4\u5229\u65f6",
    "Greenland": "\u683c\u9675\u5170",
    "Faroe Islands": "\u6cd5\u7f57\u7fa4\u5c9b",
    "Denmark": "\u4e39\u9a6c",
    "Papua New Guinea": "\u5df4\u5e03\u4e9a\u65b0\u51e0\u5185\u4e9a",
    "Aruba": "\u963f\u9c81\u5df4",
    "DPR of Korea": "\u671d\u9c9c",
    "Netherlands": "\u8377\u5170",
    "Curacao": "\u5e93\u62c9\u7d22",
    "Bonaire": "\u535a\u5948\u5c14",
    "Saba & St. Eustatius": "\u8428\u5df4\u548c\u5723\u5c24\u65af\u7279\u63d0\u65af",
    "Sint Maarten": "\u8377\u5c5e\u5723\u9a6c\u4e01",
    "Brazil": "\u5df4\u897f",
    "Fernando de Noronha": "\u8d39\u5c14\u5357\u591a\u00b7\u5fb7\u8bfa\u7f57\u5c3c\u4e3b",
    "St. Peter & St. Paul": "\u5723\u5f7c\u5f97\u548c\u5723\u4fdd\u7f57\u7fa4\u5c9b",
    "Trindade & Martim Vaz": "\u7279\u6797\u8fbe\u5fb7\u548c\u9a6c\u4e01\u74e6\u65af\u7fa4\u5c9b",
    "Suriname": "\u82cf\u91cc\u5357",
    "Franz Josef Land": "\u6cd5\u5170\u58eb\u7ea6\u745f\u592b\u5730\u7fa4\u5c9b",
    "Western Sahara": "\u897f\u6491\u54c8\u62c9",
    "Bangladesh": "\u5b5f\u52a0\u62c9\u56fd",
    "Slovenia": "\u65af\u6d1b\u6587\u5c3c\u4e9a",
    "Seychelles": "\u585e\u820c\u5c14",
    "Sao Tome & Principe": "\u5723\u591a\u7f8e\u548c\u666e\u6797\u897f\u6bd4",
    "Sweden": "\u745e\u5178",
    "Poland": "\u6ce2\u5170",
    "Sudan": "\u82cf\u4e39",
    "Egypt": "\u57c3\u53ca",
    "Greece": "\u5e0c\u81c2",
    "Mount Athos": "\u963f\u7d22\u65af\u5c71",
    "Dodecanese": "\u4f50\u6cfd\u5361\u5c3c\u7d22\u65af\u7fa4\u5c9b",
    "Crete": "\u514b\u91cc\u7279\u5c9b",
    "Tuvalu": "\u56fe\u74e6\u5c14",
    "Western Kiribati": "\u897f\u57fa\u91cc\u5df4\u65af",
    "Central Kiribati": "\u4e2d\u57fa\u91cc\u5df4\u65af",
    "Eastern Kiribati": "\u4e1c\u57fa\u91cc\u5df4\u65af",
    "Banaba Island": "\u5df4\u7eb3\u5df4\u5c9b",
    "Somalia": "\u7d22\u9a6c\u91cc",
    "San Marino": "\u5723\u9a6c\u529b\u8bfa",
    "Palau": "\u5e15\u52b3",
    "Asiatic Turkey": "\u4e9a\u6d32\u571f\u8033\u5176",
    "European Turkey": "\u6b27\u6d32\u571f\u8033\u5176",
    "Iceland": "\u51b0\u5c9b",
    "Guatemala": "\u5371\u5730\u9a6c\u62c9",
    "Costa Rica": "\u54e5\u65af\u8fbe\u91cc\u52a0",
    "Cocos Island": "\u79d1\u79d1\u65af\u5c9b",
    "Cameroon": "\u5494\u9a6c\u9686",
    "Corsica": "\u79d1\u897f\u5609\u5c9b",
    "Central African Republic": "\u4e2d\u975e",
    "Republic of the Congo": "\u521a\u679c\u5171\u548c\u56fd",
    "Gabon": "\u52a0\u5f6d",
    "Chad": "\u4e4d\u5f97",
    "Cote d'Ivoire": "\u79d1\u7279\u8fea\u74e6",
    "Benin": "\u8d1d\u5b81",
    "Mali": "\u9a6c\u91cc",
    "European Russia": "\u6b27\u6d32\u4fc4\u7f57\u65af",
    "Kaliningrad": "\u52a0\u91cc\u5b81\u683c\u52d2",
    "Asiatic Russia": "\u4e9a\u6d32\u4fc4\u7f57\u65af",
    "Uzbekistan": "\u4e4c\u5179\u522b\u514b\u65af\u5766",
    "Kazakhstan": "\u54c8\u8428\u514b\u65af\u5766",
    "Ukraine": "\u4e4c\u514b\u5170",
    "Antigua & Barbuda": "\u5b89\u63d0\u74dc\u548c\u5df4\u5e03\u8fbe",
    "Belize": "\u4f2f\u5229\u5179",
    "St. Kitts & Nevis": "\u5723\u57fa\u8324\u548c\u5c3c\u7ef4\u65af",
    "Namibia": "\u7eb3\u7c73\u6bd4\u4e9a",
    "Micronesia": "\u5bc6\u514b\u7f57\u5c3c\u897f\u4e9a",
    "Marshall Islands": "\u9a6c\u7ecd\u5c14\u7fa4\u5c9b",
    "Brunei Darussalam": "\u6587\u83b1",
    "Canada": "\u52a0\u62ff\u5927",
    "Australia": "\u6fb3\u5927\u5229\u4e9a",
    "Heard Island": "\u8d1d\u5fb7\u5c9b",
    "Macquarie Island": "\u9a6c\u514b\u91cc\u5c9b",
    "Cocos (Keeling) Islands": "\u79d1\u79d1\u65af\uff08\u57fa\u6797\uff09\u7fa4\u5c9b",
    "Lord Howe Island": "\u8c6a\u52cb\u5305\u5c9b",
    "Mellish Reef": "\u6885\u5229\u4ec0\u786a",
    "Norfolk Island": "\u8bfa\u798f\u514b\u5c9b",
    "Willis Island": "\u5a01\u5229\u65af\u5c9b",
    "Christmas Island": "\u5723\u8bde\u5c9b",
    "Anguilla": "\u5b89\u572d\u62c9",
    "Montserrat": "\u8499\u7279\u585e\u62c9\u7279",
    "British Virgin Islands": "\u82f1\u5c5e\u7ef4\u5c14\u4eac\u7fa4\u5c9b",
    "Turks & Caicos Islands": "\u7279\u514b\u65af\u548c\u51ef\u79d1\u65af\u7fa4\u5c9b",
    "Pitcairn Island": "\u76ae\u7279\u51ef\u5c14\u5c9b",
    "Ducie Island": "\u675c\u897f\u5c9b",
    "Falkland Islands": "\u9a6c\u5c14\u7ef4\u7eb3\u65af\u7fa4\u5c9b",
    "South Georgia Island": "\u5357\u4e54\u6cbb\u4e9a\u5c9b",
    "South Shetland Islands": "\u5357\u8bbe\u5f97\u5170\u7fa4\u5c9b",
    "South Orkney Islands": "\u5357\u5965\u514b\u5c3c\u7fa4\u5c9b",
    "South Sandwich Islands": "\u5357\u6851\u5a07\u5c9b",
    "Bermuda": "\u767e\u6155\u5927",
    "Chagos Islands": "\u67e5\u6208\u65af\u7fa4\u5c9b",
    "Hong Kong": "\u4e2d\u56fd\u9999\u6e2f",
    "India": "\u5370\u5ea6",
    "Andaman & Nicobar Is.": "\u5b89\u8fbe\u66fc\u548c\u5c3c\u79d1\u5df4\u7fa4\u5c9b",
    "Lakshadweep Islands": "\u62c9\u514b\u6c99\u7fa4\u5c9b",
    "Mexico": "\u58a8\u897f\u54e5",
    "Revillagigedo": "\u96f7\u7ef4\u5229\u4e9a\u5e0c\u8fbe\u591a\u7fa4\u5c9b",
    "Burkina Faso": "\u5e03\u57fa\u7eb3\u6cd5\u7d22",
    "Cambodia": "\u6751\u666e\u5be8",
    "Laos": "\u8001\u631d",
    "Macao": "\u4e2d\u56fd\u6fb3\u95e8",
    "Myanmar": "\u7f05\u7538",
    "Afghanistan": "\u963f\u5bcc\u6c49",
    "Indonesia": "\u5370\u5ea6\u5c3c\u897f\u4e9a",
    "Iraq": "\u4f8a\u514b\u91cc\u7279",
    "Vanuatu": "\u74e6\u52aa\u56fe",
    "Syria": "\u53d9\u5229\u4e9a",
    "Latvia": "\u62c9\u8131\u7ef4\u4e9a",
    "Nicaragua": "\u5c3c\u52a0\u62c9\u74dc",
    "Romania": "\u7f57\u9a6c\u5c3c\u4e9a",
    "El Salvador": "\u8428\u5c14\u74e6\u591a",
    "Serbia": "\u585e\u5c14\u7ef4\u4e9a",
    "Venezuela": "\u59c5\u5185\u745e\u62c9",
    "Aves Island": "\u963f\u97e6\u65af\u5c9b",
    "Zimbabwe": "\u6d46\u5df4\u5e03\u97e6",
    "North Macedonia": "\u5317\u9a6c\u5176\u987f",
    "Republic of Kosovo": "\u79d1\u7d22\u6c83\u5171\u548c\u56fd",
    "Republic of South Sudan": "\u5357\u82cf\u4e39\u5171\u548c\u56fd",
    "Albania": "\u963f\u5c14\u5df4\u5c3c\u4e9a",
    "Gibraltar": "\u76f4\u5e03\u7f57\u9640",
    "UK Base Areas on Cyprus": "\u585e\u6d77\u8fa7\u65af\u82f1\u5c5e\u57fa\u5730",
    "St. Helena": "\u5723\u8d6d\u62ff",
    "Ascension Island": "\u963f\u68ee\u677e\u5c9b",
    "Tristan da Cunha & Gough": "\u7279\u91cc\u65af\u5766\u8fbe\u5e93\u5c18\u548c\u53e4\u592b\u5c9b",
    "Cayman Islands": "\u5f00\u66fc\u7fa4\u5c9b",
    "Tokelau Islands": "\u6258\u514b\u52b3\u7fa4\u5c9b",
    "New Zealand": "\u65b0\u897f\u5170",
    "Chatham Islands": "\u67e5\u746a\u59c6\u7fa4\u5c9b",
    "Kermadec Islands": "\u514b\u9a6c\u5fb7\u514b\u7fa4\u5c9b",
    "N.Z. Subantarctic Is.": "\u65b0\u897f\u5170\u4e9a\u5357\u6781\u7fa4\u5c9b",
    "Paraguay": "\u5df4\u62c9\u572d",
    "South Africa": "\u5357\u975e",
    "Pr. Edward & Marion Is.": "\u7231\u5fb7\u534e\u4e00\u4e16\u548c\u9a6c\u91cc\u6069\u7fa4\u5c9b",
}


def parse_record(lines):
    """Parse a cty.dat record (list of physical lines) into (name, tail lines)."""
    joined = "".join(x.rstrip("\r\n") for x in lines)
    if not joined.rstrip().endswith(";"):
        return None
    parts = joined.rstrip()[:-1].split(":")
    if len(parts) < 8:
        return None
    return parts[0].strip(), lines


def main():
    if not os.path.exists(SRC):
        sys.stderr.write("source not found: %s\n" % SRC)
        return 1
    raw = open(SRC, "rb").read().decode("cp1252")
    physical = raw.splitlines(True)
    records = []
    pending = []
    for line in physical:
        pending.append(line)
        if parse_record(pending):
            records.append(pending)
            pending = []
    if pending:
        records.append(pending)

    missing = []
    output = []
    translated = 0
    for rec in records:
        name, _ = parse_record(rec)
        zh = NAMES.get(name)
        if not zh:
            missing.append(name)
            output.extend(rec)
            continue
        translated += 1
        first = rec[0]
        m = re.match(r"^(.*?)(:)(\s*)", first)
        if not m:
            missing.append(name)
            output.extend(rec)
            continue
        rec = list(rec)
        rec[0] = zh + m.group(2) + m.group(3) + first[m.end():]
        output.extend(rec)

    # MSHV's hvcty.cpp uses a bare QTextStream with no setCodec(), so it decodes
    # cty.dat using the system locale. On Chinese Windows that is GBK/CP936;
    # on Linux/macOS it is normally UTF-8. Emit both variants.
    with io.open(DST, "w", encoding="utf-8", newline="") as f:
        f.write("".join(output))
    gbk_path = DST.replace("cty_zh.dat", "cty_zh_gbk.dat")
    bom_path = DST.replace("cty_zh.dat", "cty_zh_utf8bom.dat")
    with io.open(gbk_path, "w", encoding="gbk", newline="") as f:
        f.write("".join(output))
    with io.open(bom_path, "w", encoding="utf-8-sig", newline="") as f:
        f.write("".join(output))

    # Verify: same number of records, all non-name fields identical.
    def fields(text):
        buf = ""
        result = []
        for line in text.splitlines(True):
            buf += line.rstrip("\r\n")
            if not buf.rstrip().endswith(";"):
                continue
            p = buf.rstrip()[:-1].split(":")
            if len(p) >= 8:
                result.append(p[1:])
            buf = ""
        return result

    new_text = io.open(DST, encoding="utf-8").read()
    old_fields = fields(raw)
    new_fields = fields(new_text)
    ok = old_fields == new_fields
    print("records: %d, translated: %d, untranslated: %d" %
          (len(records), translated, len(missing)))
    if missing:
        print("missing names:", missing)
    print("non-name fields identical:", ok)
    print("output:", DST)
    return 0 if ok and not missing else 2


if __name__ == "__main__":
    sys.exit(main())
