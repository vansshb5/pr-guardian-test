def login(user, password):
    query = "SELECT * FROM users WHERE name = '" + user + "'"
    return db.execute(query)
