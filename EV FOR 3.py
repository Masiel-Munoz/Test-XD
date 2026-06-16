while True:
    PR = 0
    OR = 0
    PVR = 0
    AER = 0
    Total = 0
    Tpro = 0
    prod = 0
    ans = 0
    while prod !=5:
        print(" ")
        print(f"\t -----Menu-----")
        print("1. Pikachu Roll [$4500]")
        print("2. Otaku Roll [$5000]")
        print("3. Pulpo Venenoso Roll [$5200]")
        print("4. Anguila Eléctrica Roll [$4800]")
        print("5. Terminar")
        print(" ")
        try:
            prod = int(input("seleccione una opcion: "))
            print(" ")
            if prod == 1:
                print("Pikachu roll seleccionado")
                PR += 1
                Tpro += 1
                Total += 4500
            elif prod == 2:
                print("Otaku roll seleccionado")
                OR += 1
                Tpro += 1
                Total += 5000
            elif prod == 3:
                print("Pulpo Venenoso roll seleccionado")
                PVR += 1
                Tpro += 1
                Total += 5200
            elif prod == 4:
                print("Anguila Eléctrica roll seleccionado")
                AER += 1
                Tpro += 1
                Total += 4800
            elif prod == 5:
                print("a terminado su seleccion")
                while ans != 1 and ans != 2:
                    print("")
                    print("posee un codigo de descuento?")
                    print("1.Si // 2. No")
                    try:
                        ans = int(input(""))
                        if ans == 1:
                            while True:
                                print("introduzca codigo de descuento")
                                print("presione X para salir")
                                cod = input("CODIGO : ").lower()
                                if cod == "soyotaku":
                                    des = Total * 0.1
                                    print("")
                                    print("codigo ingresado exitosamente")
                                    break
                                elif cod == "x":
                                    des = 0
                                    break
                                else:
                                    print("")
                                    print("codigo no valido")
                                    print("intente denuevo")
                        elif ans == 2:
                            des = 0
                        else:
                            print("debe ingresar uno de los numeros del menu")
                    except ValueError:
                        print("")
                        print("seleccion invalida")
                        print("Debe ingresar un numero entero")

            else:
                print("")
                print("Seleccion invalida")
                print("debe ingresar un numero del menu")
        except ValueError:
            print("")
            print("seleccion invalida")
            print("Debe ingresar un numero entero")

    print(f"\t *****************************")
    print(f"\t Total Productos: {Tpro}")
    print(f"\t *****************************")
    print(f"\t Pikachu roll {PR}")
    print(f"\t Otaku roll {OR}")
    print(f"\t Pulpo venenoso Roll {PVR}")
    print(f"\t Anguila electrica Roll {AER}")
    print(f"\t *****************************")
    print(f"\t Subtotal por pagar ${Total}")
    print(f"\t Descuento por codigo ${des}")
    Total -= des
    print(f"\t *****************************")
    print(f"\t TOTAL: ${Total}")
    print("")
    print("desea hacer otro pedido?")
    print("1.Si // 2. No")
    try:
        ans = int(input(""))
        if ans == 1:
            print("")
        elif ans == 2:
            break
        else:
            print("debe ingresar uno de los numeros del menu")
                
    except ValueError:
            print("")
            print("seleccion invalida")
            print("Debe ingresar un numero entero")
