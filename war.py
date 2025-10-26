def create_card(rank:str,suite:str) -> dict:
    dict_valus = {"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J": 11, "Q":12, "K":13, "A":14}
    card = {
        "rank": rank,
        "suite": suite,
        "value": dict_valus.get(rank)}
    return card





