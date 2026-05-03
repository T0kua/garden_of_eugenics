'''
HSP60 - добавляет значение к максимальной температуре
DREB1 - добавляет значение к минимальной температуре
YLDD1 - включает хромосому1
CL0RR - красный цвет
CL0RG - зеленый цвет
CL0RB - синий цвет
'''
plant = {
    "chromosomes": [
        # Хромосома 1
        {
            "genes": [
                {"name": "HSP60", "alleles": {
                    "A": {"heat_resistance": 2.0},
                    "a": {"heat_resistance": 0.5}
                }},
                {"name": "DREB1", "alleles": {
                    "B": {"freeze_resistance": 2},
                    "b": {"freeze_resistance": 0.5},
                }}
            ]
        },
        # Хромосома 2
        {
            "genes": [
                {"name": "YLDD1", "alleles": {
                    "C": {"chromosome1_allow": True},
                    "c": {"chromosome1_allow": False},
                }}
            ]
        },
        # Хромосома 3
        {
            "genes": [
                {"name": "CL0RR", "alleles": {
                    "R": {"RED": 0.5},
                    "r": {"RED": 0.0},
                }},
                {"name": "CL0RG", "alleles": {
                    "G": {"GREEN": 0.5},
                    "g": {"GREEN": 0.0},
                }},
                {"name": "CL0RB", "alleles": {
                    "B": {"BLUE": 0.5},
                    "b": {"BLUE": 0.0},
                }},
            ]
        }
    ]
}