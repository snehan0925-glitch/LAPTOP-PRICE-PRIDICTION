from member_01_backend.app import app, initialise

if __name__ == "__main__":
    initialise()
    app.run(host="127.0.0.1", port=5000, debug=False)
