student_data = {
    "id1": {"name": "Sara", "class": "V", "subject_intergrated": "English, Maths, Science"},
    "id2": {"name": "David", "class": "V", "subject_intergrated": "English, Maths, Science"},
    "id3": {"name": "Sara", "class": "V", "subject_intergrated": "English, Maths, Science"},
     "id4": {"name": "Surya", "class": "V", "subject_intergrated": "English, Maths, Science"}

}

result = {}
seen_keys = []
for student_id, details in student_data.items():
    unique = details["name"]
    if unique not in seen_keys:
        result[student_id] = details
        seen_keys.append(unique)

for k, v in result.items():
    print(k, ":" , v)