def login(data):
    password = data['password']
    return {'accepted': bool(password)}
