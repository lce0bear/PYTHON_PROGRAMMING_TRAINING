class VISACard:
    def __init__(self,holder_name,card_number):
        self.holder_name = holder_name
        self.card_number = card_number
    def display_details(self):
        return self.holder_name+'\n'+self.card_number
    def compute_reward_points(self,purchase_type,amount):
        if amount>0:
            reward=amount*(1/100)
            return reward
        else:
            return "INVALID AMOUNT"

class HPVISACard(VISACard):
    def compute_reward_points(self,purchase_type,amount):
        if amount>0 and purchase_type=="Fuel":
            reward= amount*(1/100)
            return reward+10
        elif amount>0:
            reward= amount*(1/100)
            return reward
        else:
            return "INVALID AMOUNT"
        
# Main
card_name=input("Enter Card Type (VISA/HPVISA):").strip()
if card_name not in ["VISA","HPVISA"]:
    print("INVALID CARD NAME")
else:
    holder_name=input("Enter Card Holder Name:")
    card_number=input("Enter Card Number:")
    if card_name=="VISA":
        account=VISACard(holder_name,card_number)
    else:
        account=HPVISACard(holder_name,card_number)
    amount=float(input("Enter Transaction Amount:"))
    purchase_type=input("Enter Purchase Type:")
    print(account.display_details())
    print(f"The Rewards for {card_name} card is:",account.compute_reward_points(purchase_type,amount))





