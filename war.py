def create_card(rank:str,suite:str) -> dict:
    dict_valus = {"2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, "9":9, "10":10, "J": 11, "Q":12, "K":13, "A":14}
    card = {
        "rank": rank,
        "suite": suite,
        "value": dict_valus.get(rank)}
    return card


def compare_cards(p1_card:dict, p2_card:dict) -> str:
    p1_card_value = p1_card.get("value")
    p2_card_value = p2_card.get("value")
    if p1_card_value > p2_card_value:
        return "p1"
    elif p2_card_value > p1_card_value:
        return "p2"
    return "WAR"
    


