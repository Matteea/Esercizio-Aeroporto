from it.google.aereo.Aereo import Aereo
from it.google.aeroporto.Aeroporto import Aeroporto
from it.google.persona.Capitano import Capitano
from it.google.persona.CartaDimbarco import CartaDimbarco
from it.google.persona.Crew import Crew
from it.google.persona.Passeggero import Passeggero

capitano1 = Capitano("Dario", 54, 213)
capitano2 = Capitano("Lucia", 48, 178)
capitano3 = Capitano("Luca", 30, 20)
crew1 = Crew("Giovanni", 32, "Attendant")
crew2 = Crew("Alessia", 21, "Hostess")
crew3 = Crew("Marco", 31, "Director")
crew4 = Crew("Giorgia", 42, "Engineer")
carta1 = CartaDimbarco("328294")
carta2 = CartaDimbarco("94234924")
carta3 = CartaDimbarco("594353958")
passeggero1 = Passeggero("Steven", 21, carta1)
passeggero2 = Passeggero("George", 21, carta1)
passeggero3 = Passeggero("John", 21, carta2)
passeggero4 = Passeggero("Alicia", 21, carta1)
passeggero5 = Passeggero("Elizabeth", 21, carta1)
passeggero6 = Passeggero("Carl", 21, carta1)
passeggero7 = Passeggero("Cassie", 21, carta2)
passeggero8 = Passeggero("Nadia", 21, carta3)
passeggero9 = Passeggero("Fred", 21, carta2)
aereo1 = Aereo(5, 200, "328294")
aereo2 = Aereo(3, 150, "94234924")
aereo3 = Aereo(1, 10, "594353958")
aeroporto = Aeroporto(2, "Linate")

aereo1.add_captain(capitano3)
aereo1.add_captain(capitano1)

aereo2.add_captain(capitano3)
aereo2.add_captain(capitano2)

aereo3.add_captain(capitano3)

aereo1.add_crew(crew1)

aereo2.add_crew(crew1)
aereo2.add_crew(crew2)

aereo3.add_crew(crew3)
aereo3.add_crew(crew4)

aereo1.add_passenger(passeggero1)
aereo1.add_passenger(passeggero2)
aereo1.add_passenger(passeggero3)
aereo1.add_passenger(passeggero4)
aereo1.add_passenger(passeggero5)
aereo1.add_passenger(passeggero6)
aereo1.add_passenger(passeggero1)

aereo2.add_passenger(passeggero1)
aereo2.add_passenger(passeggero3)
aereo2.add_passenger(passeggero7)
aereo2.add_passenger(passeggero9)
aereo2.add_passenger(passeggero3)

aereo3.add_passenger(passeggero3)
aereo3.add_passenger(passeggero8)
aereo3.add_passenger(passeggero8)

aeroporto.add_plane(aereo1)
aeroporto.add_plane(aereo2)
aeroporto.add_plane(aereo3)

print(aereo1.info_people())