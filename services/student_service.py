from repositories import student_repository

def create_student(db,student):
    existing_student = student_repository.get_by_email(db,student.email)
    if existing_student:
        raise ValueError("Email already exists")
    return student_repository.create(db,student)

def get_students(db,skip,limit,department,min_age,search,sort_by,order):
    return student_repository.get_all(db,skip,limit,department,min_age,search,sort_by,order)

def get_by_id(db,id):
    s = student_repository.get_by_id(db,id)
    if not s:
        raise ValueError(f"Student with ID: {id} is not found")
    return s

def update_student(id, student_data, db):
    s = get_by_id(db,id)
    return student_repository.update(s, db, student_data)

def update_student_partial(id, student_data, db):
    s = get_by_id(db,id)
    return student_repository.update_partial(s, db, student_data)

def delete_student(id, db):
    s = get_by_id(db, id)
    student_repository.delete(s, db)
    return {"message": f"student with id : {id} is deleted from the database"}