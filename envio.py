
class Envio:
    def __init__(self,cp, direccion, tipo_envio, forma_pago, pais):
        self.cp = cp
        self.direccion = direccion
        self.tipo_envio = tipo_envio
        self.forma_pago = forma_pago
        self.pais = pais

    def __str__(self) -> str:
        return (f"| Código Postal: {self.cp:<12} | Dirección: {self.direccion:^25} | "
                f"Tipo de envío: {self.tipo_envio:^5} | Forma de pago: {self.forma_pago:^5} | País: {self.pais:>15} |")


if __name__ == '__main__':
    env = Envio("DFR3455GHF", "9 de julio 252", 4, 2, "agentina")
    print(env)
