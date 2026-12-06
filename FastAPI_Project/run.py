import uvicorn

if __name__ == "__main__":
    # uvicorn.run(
    #     "app.main:app",
    #     host="127.0.0.1",
    #     port=8000,
    #     reload=True
    # )
         uvicorn.run(
         "app.myown_code:app",
         host="127.0.0.1",
         port=8001,
         reload=True
     )











'''import uvicorn

if __name__ == "__main__":

    choice = input("Which app do you want to run? ")

    if choice == "main":
        app_name = "app.main:app"
        port = 8000

    elif choice == "employee":
        app_name = "app.employee:app"
        port = 8001

    else:
        print("Invalid application")
        exit()

    uvicorn.run(
        app_name,
        host="127.0.0.1",
        port=port,
        reload=True
    )'''