estadocivil = input("Introduza Estado Civil [S;C;V]\n-->")

match estadocivil:
        case "S":
           print("Solteiro")
        case "C":
           print("Casado")
        case "V":
            print("Viuvo")
        case _:
            print("Estado Civil inválido.")
