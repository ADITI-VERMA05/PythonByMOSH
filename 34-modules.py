# import convertors
# convertors.kg_to_lbs()
# convertors.lbs_to_kg()

from convertors import kg_to_lbs
weight = 70
weight_in_lbs = kg_to_lbs(weight)
print(f"{weight_in_lbs} lbs")

from convertors import lbs_to_kg
weight = 12
weight_in_kgs = lbs_to_kg(weight)
print(f"{weight_in_kgs} kg")