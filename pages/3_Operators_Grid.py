import streamlit as st
import folium
from streamlit_folium import st_folium

st.set_page_config(page_title="Pakistan Grid Operators", layout="wide")
st.title("Pakistan System & Distribution Operators")
st.write("Overview of transmission, distribution, and utility operators across Pakistan.")

operators = [
    {
        "Operator": "NTDC / System Operator (NGC)",
        "Role": "High-voltage transmission (500 kV / 220 kV) & system operation",
        "Coverage": "National (interconnected with K-Electric at KKI, NKI, KDA-33 & Dhabeji)"
    },
    {
        "Operator": "K-Electric",
        "Role": "Vertically integrated generation, transmission & distribution",
        "Coverage": "Karachi Division, Dhabeji & Gharo (Thatta), and Hub, Vinder, Uthal & Bela (Lasbela)"
    },
    {
        "Operator": "LESCO / IESCO / MEPCO / FESCO / GEPCO",
        "Role": "Distribution Companies (DISCOs)",
        "Coverage": "Punjab & Islamabad Capital Territory"
    },
    {
        "Operator": "PESCO / TESCO",
        "Role": "Distribution Companies (DISCOs)",
        "Coverage": "Khyber Pakhtunkhwa & merged tribal districts"
    },
    {
        "Operator": "HESCO / SEPCO",
        "Role": "Distribution Companies (DISCOs)",
        "Coverage": "Sindh (outside K-Electric service territory)"
    },
    {
        "Operator": "QESCO",
        "Role": "Distribution Company (DISCO)",
        "Coverage": "Balochistan (outside Hub, Vinder, Uthal & Bela covered by K-Electric)"
    }
]

st.dataframe(operators, use_container_width=True)

st.divider()
st.subheader("National Distribution Coverage & K-Electric Grid Infrastructure Map")
st.caption("All utility boundaries are clipped strictly inside Pakistan's national border. Toggle DISCO zones, NTDC–KE interconnections, and K-Electric grid stations via the top-right layer control.")

pakistan_discos_geojson = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "properties": {
                "code": "K-Electric",
                "name": "K-Electric Limited (KE)",
                "province": "Sindh & Balochistan",
                "coverage": "Karachi Division, Dhabeji, Gharo, Hub, Vinder, Uthal, Bela",
                "color": "#ff6600"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            66.2,
                            26.15
                        ],
                        [
                            66.38,
                            26.3
                        ],
                        [
                            66.65,
                            26.25
                        ],
                        [
                            66.75,
                            25.75
                        ],
                        [
                            66.95,
                            25.25
                        ],
                        [
                            67.32,
                            25.32
                        ],
                        [
                            67.48,
                            25.1
                        ],
                        [
                            67.62,
                            24.9
                        ],
                        [
                            67.62,
                            24.7
                        ],
                        [
                            67.1509,
                            24.7
                        ],
                        [
                            67.1454,
                            24.72
                        ],
                        [
                            66.98,
                            24.8
                        ],
                        [
                            66.85,
                            24.83
                        ],
                        [
                            66.66,
                            24.84
                        ],
                        [
                            66.68,
                            24.95
                        ],
                        [
                            66.63,
                            25.15
                        ],
                        [
                            66.55,
                            25.35
                        ],
                        [
                            66.3728,
                            25.4251
                        ],
                        [
                            66.3642,
                            25.4244
                        ],
                        [
                            66.35,
                            25.5
                        ],
                        [
                            66.2,
                            26.15
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "HESCO",
                "name": "Hyderabad Electric Supply Company (HESCO)",
                "province": "Lower & Central Sindh",
                "coverage": "Hyderabad, Thatta (excl. Dhabeji/Gharo), Badin, Jamshoro, Mirpurkhas, Tharparkar, Umerkot, Shaheed Benazirabad, Sanghar",
                "color": "#2b8cbe"
            },
            "geometry": {
                "type": "MultiPolygon",
                "coordinates": [
                    [
                        [
                            [
                                67.35,
                                26.2
                            ],
                            [
                                68.25,
                                26.65
                            ],
                            [
                                69.9772,
                                26.6234
                            ],
                            [
                                70.1689,
                                26.4919
                            ],
                            [
                                70.2829,
                                25.7222
                            ],
                            [
                                70.8447,
                                25.2151
                            ],
                            [
                                71.0432,
                                24.3565
                            ],
                            [
                                68.8426,
                                24.3591
                            ],
                            [
                                68.25,
                                24.05
                            ],
                            [
                                67.85,
                                24.1
                            ],
                            [
                                67.4437,
                                23.98
                            ],
                            [
                                67.22,
                                24.45
                            ],
                            [
                                67.1509,
                                24.7
                            ],
                            [
                                67.62,
                                24.7
                            ],
                            [
                                67.62,
                                24.9
                            ],
                            [
                                67.48,
                                25.1
                            ],
                            [
                                67.32,
                                25.32
                            ],
                            [
                                67.1969,
                                25.2967
                            ],
                            [
                                67.2,
                                25.32
                            ],
                            [
                                67.35,
                                26.2
                            ]
                        ]
                    ],
                    [
                        [
                            [
                                67.1225,
                                24.7311
                            ],
                            [
                                67.1225,
                                24.7311
                            ],
                            [
                                67.1454,
                                24.72
                            ],
                            [
                                67.1225,
                                24.7311
                            ]
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "SEPCO",
                "name": "Sukkur Electric Power Company (SEPCO)",
                "province": "Upper Sindh",
                "coverage": "Sukkur, Larkana, Khairpur, Dadu, Naushahro Feroze, Jacobabad, Shikarpur, Ghotki, Kashmore, Qambar Shahdadkot",
                "color": "#08519c"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            70.5,
                            28.55
                        ],
                        [
                            70.5,
                            27.8784
                        ],
                        [
                            69.5144,
                            26.941
                        ],
                        [
                            70.1202,
                            26.5253
                        ],
                        [
                            69.9772,
                            26.6234
                        ],
                        [
                            68.25,
                            26.65
                        ],
                        [
                            67.0,
                            26.1
                        ],
                        [
                            67.0,
                            28.55
                        ],
                        [
                            70.5,
                            28.55
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "QESCO",
                "name": "Quetta Electric Supply Company (QESCO)",
                "province": "Balochistan",
                "coverage": "Quetta, Gwadar, Turbat, Khuzdar, Sibi, Zhob, Loralai, Chaman, Mastung (excl. KE Lasbela corridor)",
                "color": "#8c6d31"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            70.5,
                            28.55
                        ],
                        [
                            67.35,
                            28.55
                        ],
                        [
                            67.0,
                            28.55
                        ],
                        [
                            67.0,
                            26.1
                        ],
                        [
                            67.35,
                            26.254
                        ],
                        [
                            67.35,
                            26.2
                        ],
                        [
                            67.2,
                            25.32
                        ],
                        [
                            67.1969,
                            25.2967
                        ],
                        [
                            67.32,
                            25.32
                        ],
                        [
                            66.95,
                            25.25
                        ],
                        [
                            66.75,
                            25.75
                        ],
                        [
                            66.65,
                            26.25
                        ],
                        [
                            66.38,
                            26.3
                        ],
                        [
                            66.2,
                            26.15
                        ],
                        [
                            66.35,
                            25.5
                        ],
                        [
                            66.3642,
                            25.4244
                        ],
                        [
                            65.5,
                            25.35
                        ],
                        [
                            64.5304,
                            25.237
                        ],
                        [
                            63.5,
                            25.2
                        ],
                        [
                            62.9057,
                            25.2184
                        ],
                        [
                            62.2,
                            25.15
                        ],
                        [
                            61.62,
                            25.12
                        ],
                        [
                            61.8742,
                            26.24
                        ],
                        [
                            62.8,
                            26.6
                        ],
                        [
                            63.3166,
                            26.7565
                        ],
                        [
                            63.2339,
                            27.217
                        ],
                        [
                            62.7554,
                            27.3789
                        ],
                        [
                            62.7278,
                            28.2596
                        ],
                        [
                            61.7719,
                            28.6993
                        ],
                        [
                            61.3693,
                            29.3033
                        ],
                        [
                            60.8742,
                            29.8292
                        ],
                        [
                            62.5499,
                            29.3186
                        ],
                        [
                            63.5503,
                            29.4683
                        ],
                        [
                            64.148,
                            29.3408
                        ],
                        [
                            64.3504,
                            29.56
                        ],
                        [
                            65.0469,
                            29.4722
                        ],
                        [
                            66.3465,
                            29.8879
                        ],
                        [
                            66.3815,
                            30.7389
                        ],
                        [
                            66.55,
                            31.15
                        ],
                        [
                            66.9389,
                            31.3049
                        ],
                        [
                            67.6834,
                            31.3032
                        ],
                        [
                            67.7927,
                            31.5829
                        ],
                        [
                            68.5569,
                            31.7133
                        ],
                        [
                            68.9267,
                            31.6202
                        ],
                        [
                            69.3178,
                            31.9014
                        ],
                        [
                            69.2903,
                            32.2
                        ],
                        [
                            70.5,
                            32.2
                        ],
                        [
                            70.5,
                            28.55
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "MEPCO",
                "name": "Multan Electric Power Company (MEPCO)",
                "province": "Southern Punjab",
                "coverage": "Multan, Bahawalpur, Dera Ghazi Khan, Rahim Yar Khan, Sahiwal, Vehari, Khanewal, Muzaffargarh, Pakpattan, Rajanpur",
                "color": "#31a354"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            71.15,
                            30.65
                        ],
                        [
                            72.15,
                            30.8
                        ],
                        [
                            74.3437,
                            30.8933
                        ],
                        [
                            73.9,
                            30.4
                        ],
                        [
                            73.4506,
                            29.9764
                        ],
                        [
                            72.8238,
                            28.9616
                        ],
                        [
                            71.7777,
                            27.9132
                        ],
                        [
                            70.6165,
                            27.9892
                        ],
                        [
                            70.5,
                            27.8784
                        ],
                        [
                            70.5,
                            28.55
                        ],
                        [
                            70.5,
                            31.0111
                        ],
                        [
                            71.15,
                            30.65
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "FESCO",
                "name": "Faisalabad Electric Supply Company (FESCO)",
                "province": "Central & Western Punjab",
                "coverage": "Faisalabad, Sargodha, Jhang, Mianwali, Toba Tek Singh, Chiniot, Khushab, Bhakkar",
                "color": "#74c476"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            71.15,
                            33.05
                        ],
                        [
                            72.15,
                            32.75
                        ],
                        [
                            73.35,
                            32.25
                        ],
                        [
                            73.45,
                            31.15
                        ],
                        [
                            72.15,
                            30.8
                        ],
                        [
                            71.15,
                            30.65
                        ],
                        [
                            70.8,
                            30.8444
                        ],
                        [
                            70.8,
                            31.85
                        ],
                        [
                            71.15,
                            33.05
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "LESCO",
                "name": "Lahore Electric Supply Company (LESCO)",
                "province": "Central-East Punjab",
                "coverage": "Lahore, Kasur, Okara, Sheikhupura, Nankana Sahib",
                "color": "#006d2c"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            74.926,
                            32.05
                        ],
                        [
                            74.55,
                            31.8
                        ],
                        [
                            74.4059,
                            31.6926
                        ],
                        [
                            74.55,
                            31.2
                        ],
                        [
                            74.4214,
                            30.9798
                        ],
                        [
                            74.2147,
                            30.75
                        ],
                        [
                            74.2147,
                            30.75
                        ],
                        [
                            74.3437,
                            30.8933
                        ],
                        [
                            73.3539,
                            30.8512
                        ],
                        [
                            73.3645,
                            31.127
                        ],
                        [
                            73.45,
                            31.15
                        ],
                        [
                            73.3905,
                            31.8041
                        ],
                        [
                            73.4,
                            32.05
                        ],
                        [
                            74.926,
                            32.05
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "GEPCO",
                "name": "Gujranwala Electric Power Company (GEPCO)",
                "province": "North-East Punjab",
                "coverage": "Gujranwala, Sialkot, Gujrat, Narowal, Hafizabad, Mandi Bahauddin",
                "color": "#41ab5d"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            74.3349,
                            32.9923
                        ],
                        [
                            74.4516,
                            32.7649
                        ],
                        [
                            75.2586,
                            32.2711
                        ],
                        [
                            74.8508,
                            32.0
                        ],
                        [
                            74.926,
                            32.05
                        ],
                        [
                            73.4,
                            32.05
                        ],
                        [
                            73.3981,
                            32.0
                        ],
                        [
                            73.3727,
                            32.0
                        ],
                        [
                            73.35,
                            32.25
                        ],
                        [
                            73.25,
                            32.2917
                        ],
                        [
                            73.25,
                            32.9
                        ],
                        [
                            74.3349,
                            32.9923
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "IESCO",
                "name": "Islamabad Electric Supply Company (IESCO)",
                "province": "Islamabad & Northern Punjab",
                "coverage": "Islamabad (ICT), Rawalpindi, Attock, Chakwal, Jhelum",
                "color": "#6a51a3"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            72.35,
                            34.05
                        ],
                        [
                            73.7,
                            34.05
                        ],
                        [
                            73.7,
                            32.9383
                        ],
                        [
                            73.25,
                            32.9
                        ],
                        [
                            73.25,
                            32.7662
                        ],
                        [
                            72.2847,
                            32.6939
                        ],
                        [
                            72.15,
                            32.75
                        ],
                        [
                            71.7,
                            32.885
                        ],
                        [
                            71.7,
                            33.4
                        ],
                        [
                            72.35,
                            34.05
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "TESCO",
                "name": "Tribal Areas Electricity Supply Company (TESCO)",
                "province": "Merged Tribal Districts (KP)",
                "coverage": "Khyber, Bajaur, Mohmand, Kurram, Orakzai, North Waziristan, South Waziristan",
                "color": "#fb6a4a"
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": [
                    [
                        [
                            71.55,
                            34.3
                        ],
                        [
                            70.75,
                            33.3
                        ],
                        [
                            70.4567,
                            32.2
                        ],
                        [
                            69.2903,
                            32.2
                        ],
                        [
                            69.2625,
                            32.5019
                        ],
                        [
                            69.55,
                            32.95
                        ],
                        [
                            70.1,
                            33.15
                        ],
                        [
                            70.3236,
                            33.3585
                        ],
                        [
                            69.9305,
                            33.85
                        ],
                        [
                            70.35,
                            34.02
                        ],
                        [
                            70.8818,
                            33.9889
                        ],
                        [
                            71.1568,
                            34.3489
                        ],
                        [
                            71.115,
                            34.7331
                        ],
                        [
                            71.4431,
                            35.05
                        ],
                        [
                            71.65,
                            35.05
                        ],
                        [
                            71.55,
                            34.3
                        ]
                    ]
                ]
            }
        },
        {
            "type": "Feature",
            "properties": {
                "code": "PESCO",
                "name": "Peshawar Electric Supply Company (PESCO)",
                "province": "Khyber Pakhtunkhwa",
                "coverage": "Peshawar, Mardan, Swat, Abbottabad, Haripur, Mansehra, Kohat, Bannu, Dera Ismail Khan, Swabi, Nowshera, Chitral",
                "color": "#e31a1c"
            },
            "geometry": {
                "type": "MultiPolygon",
                "coordinates": [
                    [
                        [
                            [
                                71.55,
                                35.1532
                            ],
                            [
                                71.4988,
                                35.6506
                            ],
                            [
                                71.2623,
                                36.0744
                            ],
                            [
                                71.8463,
                                36.5099
                            ],
                            [
                                72.55,
                                36.75
                            ],
                            [
                                73.4,
                                36.82
                            ],
                            [
                                73.9134,
                                36.8325
                            ],
                            [
                                74.1,
                                35.2
                            ],
                            [
                                73.9729,
                                34.5139
                            ],
                            [
                                73.7499,
                                34.3177
                            ],
                            [
                                73.878,
                                34.0011
                            ],
                            [
                                73.85,
                                33.85
                            ],
                            [
                                73.7,
                                33.85
                            ],
                            [
                                73.7,
                                34.05
                            ],
                            [
                                72.35,
                                34.05
                            ],
                            [
                                71.7,
                                33.4
                            ],
                            [
                                71.7,
                                32.885
                            ],
                            [
                                71.15,
                                33.05
                            ],
                            [
                                70.8,
                                31.85
                            ],
                            [
                                70.8,
                                31.1
                            ],
                            [
                                70.5,
                                31.1
                            ],
                            [
                                70.5,
                                32.2
                            ],
                            [
                                70.4567,
                                32.2
                            ],
                            [
                                70.75,
                                33.3
                            ],
                            [
                                71.55,
                                34.3
                            ],
                            [
                                71.65,
                                35.05
                            ],
                            [
                                71.4431,
                                35.05
                            ],
                            [
                                71.115,
                                34.7331
                            ],
                            [
                                71.55,
                                35.1532
                            ]
                        ]
                    ],
                    [
                        [
                            [
                                72.205,
                                32.7271
                            ],
                            [
                                72.15,
                                32.75
                            ],
                            [
                                72.205,
                                32.7271
                            ],
                            [
                                72.205,
                                32.7271
                            ]
                        ]
                    ]
                ]
            }
        }
    ]
}

ntdc_ke_interconnections = [
    {
        "name": "500/220 kV KKI Grid Station (KANUPP–KE Interconnection)",
        "voltage": "500 kV / 220 kV",
        "lat": 24.9211,
        "lon": 66.8436,
        "role": "Primary 500 kV National Grid & K-2/K-3 nuclear power evacuation interconnection near Mauripur / Hawkesbay."
    },
    {
        "name": "500/220 kV NKI Grid Station (New Karachi Interconnection)",
        "voltage": "500 kV / 220 kV",
        "lat": 25.0485,
        "lon": 67.1150,
        "role": "Major northern 500 kV NTDC–KE bulk power transfer point feeding North Karachi & Surjani corridors."
    },
    {
        "name": "220 kV KDA Scheme-33 Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.9781,
        "lon": 67.1578,
        "role": "Legacy 220 kV NTDC–KE interconnection hub via Jamshoro–KDA-33 double-circuit lines."
    },
    {
        "name": "220 kV Dhabeji Grid Station (NOR-112 / KE)",
        "voltage": "220 kV / 132 kV",
        "lat": 24.8001,
        "lon": 67.5128,
        "role": "Eastern NTDC–KE interconnection point supporting Dhabeji SEZ, Gharo wind corridor & eastern Karachi."
    }
]

ke_major_grids = [
    {
        "name": "220 kV Bin Qasim (BQPS-I/II/III) Grid",
        "voltage": "220 kV / 132 kV",
        "lat": 24.7875,
        "lon": 67.3562,
        "role": "Main thermal generation evacuation & eastern industrial transmission hub."
    },
    {
        "name": "220 kV Pipri Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.8595,
        "lon": 67.3450,
        "role": "Key 220 kV ring substation linking Bin Qasim, Dhabeji, and Korangi/Landhi."
    },
    {
        "name": "220 kV Baldia Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.9482,
        "lon": 66.9355,
        "role": "Western 220 kV ring hub connecting KKI, HUBCO corridor, and SITE industrial area."
    },
    {
        "name": "220 kV Lalazar / Defence Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.8350,
        "lon": 67.0325,
        "role": "Southern 220 kV GIS load-center grid feeding Clifton, DHA, and Saddar."
    },
    {
        "name": "220 kV SITE Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 24.9045,
        "lon": 66.9930,
        "role": "Core industrial 220/132 kV transformation station for Sindh Industrial Trading Estate."
    },
    {
        "name": "220 kV Surjani Grid Station",
        "voltage": "220 kV / 132 kV",
        "lat": 25.0250,
        "lon": 67.0650,
        "role": "TP-1000 northern ring substation serving Surjani Town & New Karachi expansion."
    },
    {
        "name": "132 kV North Karachi Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.9855,
        "lon": 67.0642,
        "role": "Major 132 kV distribution grid feeding North Karachi residential & industrial sectors."
    },
    {
        "name": "132 kV Federal B Area Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.9365,
        "lon": 67.0785,
        "role": "Central district 132 kV substation serving FB Area, North Nazimabad, and Liaquatabad."
    },
    {
        "name": "132 kV Gulshan-e-Iqbal Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.9180,
        "lon": 67.0970,
        "role": "High-density urban 132 kV grid serving Gulshan-e-Iqbal and University Road."
    },
    {
        "name": "132 kV Korangi Town Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 24.8380,
        "lon": 67.1350,
        "role": "Major industrial & residential 132 kV hub for Korangi Industrial Area."
    },
    {
        "name": "132 kV Hub Chowki Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 25.0280,
        "lon": 66.8980,
        "role": "Primary Balochistan border substation serving Hub industrial zone & Lasbela feeder."
    },
    {
        "name": "132 kV Uthal Grid Station",
        "voltage": "132 kV / 11 kV",
        "lat": 25.8072,
        "lon": 66.6219,
        "role": "Northern KE transmission substation supplying Uthal, Vinder, and Bela in Balochistan."
    }
]

m = folium.Map(location=[28.80, 68.50], zoom_start=5, tiles="CartoDB positron")

for feature in pakistan_discos_geojson["features"]:
    props = feature["properties"]
    fg = folium.FeatureGroup(name=f"Zone: {props['code']} ({props['province']})", show=True)

    folium.GeoJson(
        feature,
        style_function=lambda f, c=props["color"]: {
            "fillColor": c,
            "color": "#222222",
            "weight": 1.5,
            "fillOpacity": 0.28
        },
        highlight_function=lambda f: {
            "weight": 3,
            "fillOpacity": 0.52
        },
        tooltip=folium.GeoJsonTooltip(
            fields=["code", "name", "province", "coverage"],
            aliases=["Utility:", "Full Name:", "Region:", "Key Districts:"],
            style="background-color: white; color: #222; font-family: sans-serif; font-size: 12px; padding: 8px;"
        )
    ).add_to(fg)

    fg.add_to(m)

interconn_group = folium.FeatureGroup(name="NTDC–KE Interconnections (500/220 kV)", show=True)
for pt in ntdc_ke_interconnections:
    popup_html = f"""
    <b>{pt['name']}</b><br>
    <b>Voltage:</b> {pt['voltage']}<br>
    <b>Role:</b> {pt['role']}
    """
    folium.Marker(
        location=[pt["lat"], pt["lon"]],
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=f"[Interconnection] {pt['name']}",
        icon=folium.Icon(color="red", icon="exchange", prefix="fa")
    ).add_to(interconn_group)
interconn_group.add_to(m)

ke_grids_group = folium.FeatureGroup(name="K-Electric Major Grids (220/132 kV)", show=True)
for grid in ke_major_grids:
    is_220 = "220 kV" in grid["voltage"]
    popup_html = f"""
    <b>{grid['name']}</b><br>
    <b>Voltage:</b> {grid['voltage']}<br>
    <b>Role:</b> {grid['role']}
    """
    folium.Marker(
        location=[grid["lat"], grid["lon"]],
        popup=folium.Popup(popup_html, max_width=280),
        tooltip=f"[{grid['voltage']}] {grid['name']}",
        icon=folium.Icon(
            color="orange" if is_220 else "cadetblue",
            icon="bolt",
            prefix="fa"
        )
    ).add_to(ke_grids_group)
ke_grids_group.add_to(m)

legend_html = """
<div style="
    position: fixed;
    bottom: 25px;
    right: 25px;
    z-index: 9999;
    background-color: white;
    padding: 12px 14px;
    border: 1.5px solid #888;
    border-radius: 6px;
    font-family: sans-serif;
    font-size: 12px;
    line-height: 1.6;
    box-shadow: 0 2px 6px rgba(0,0,0,0.2);
">
    <b>Grid & DISCO Map Legend</b><br>
    <span style="color:#d9534f;">&#9679;</span> NTDC–KE Interconnection (500/220 kV)<br>
    <span style="color:#f0ad4e;">&#9679;</span> K-Electric 220 kV Grid Station<br>
    <span style="color:#5bc0de;">&#9679;</span> K-Electric 132 kV Grid Station<br>
    <hr style="margin: 5px 0;">
    <span style="color:#ff6600;">&#9632;</span> K-Electric &nbsp;
    <span style="color:#2b8cbe;">&#9632;</span> HESCO &nbsp;
    <span style="color:#08519c;">&#9632;</span> SEPCO<br>
    <span style="color:#8c6d31;">&#9632;</span> QESCO &nbsp;
    <span style="color:#31a354;">&#9632;</span> Punjab DISCOs &nbsp;
    <span style="color:#6a51a3;">&#9632;</span> IESCO<br>
    <span style="color:#e31a1c;">&#9632;</span> PESCO / TESCO
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))

folium.LayerControl(collapsed=True).add_to(m)
st_folium(m, width="100%", height=640)

