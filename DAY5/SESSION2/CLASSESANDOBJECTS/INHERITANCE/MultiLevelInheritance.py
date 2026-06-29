class Grandfather:
    def GrandfatherSkill(self):
        print("Woman Beater\nPrePOCSO Enjoyer")

class Father(Grandfather):
    def FatherSkill(self):
        print("Deadbeat")

class Son(Father):
    def SonSkill(self):
        print("Fights baboons in the African savanna.")

# Instances
son=Son()
son.GrandfatherSkill()
son.FatherSkill()
son.SonSkill()
