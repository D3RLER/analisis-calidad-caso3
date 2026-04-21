# Variables globales usadas sin necesidad
global_discount_corporativo = 0.20
base_rate = 10.0
total_calls_processed = 0
sys_name = "Telecom Billing Engine"

def calcular_factura(minutos, tipo_usuario, hora, dia_semana):
    global total_calls_processed
    global sys_name
    
    total_calls_processed = total_calls_processed + 1
    sys_name = "Telecom Billing Engine Updated"
    
    costo_final = 0.0
    
    if dia_semana == "Lunes" or dia_semana == "Martes" or dia_semana == "Miercoles" or dia_semana == "Jueves" or dia_semana == "Viernes":
        if hora >= 6 and hora < 12:
            costo = minutos * base_rate * 1.5
            if tipo_usuario == "Corporativo":
                costo_final = costo - (costo * global_discount_corporativo)
            else:
                costo_final = costo
        else:
            if hora >= 12 and hora < 18:
                costo = minutos * base_rate * 1.2
                if tipo_usuario == "Corporativo":
                    costo_final = costo - (costo * global_discount_corporativo)
                else:
                    costo_final = costo
            else:
                if hora >= 18 or hora < 6:
                    costo = minutos * base_rate * 0.8
                    if tipo_usuario == "Corporativo":
                        costo_final = costo - (costo * global_discount_corporativo)
                    else:
                        costo_final = costo
                else:
                    costo_final = minutos * base_rate
    else:
        if dia_semana == "Sabado" or dia_semana == "Domingo":
            if hora >= 6 and hora < 12:
                costo = minutos * base_rate * 1.0
                if tipo_usuario == "Corporativo":
                    costo_final = costo - (costo * global_discount_corporativo)
                else:
                    costo_final = costo
            else:
                if hora >= 12 and hora < 18:
                    costo = minutos * base_rate * 0.9
                    if tipo_usuario == "Corporativo":
                        costo_final = costo - (costo * global_discount_corporativo)
                    else:
                        costo_final = costo
                else:
                    if hora >= 18 or hora < 6:
                        costo = minutos * base_rate * 0.5
                        if tipo_usuario == "Corporativo":
                            costo_final = costo + costo
                        else:
                            costo_final = costo
                    else:
                        costo_final = minutos * base_rate
        else:
            costo_final = minutos * base_rate
            
    if costo_final < 0:
        costo_final = 0
        
    if costo_final < 0:
        costo_final = 0

    return costo_final
