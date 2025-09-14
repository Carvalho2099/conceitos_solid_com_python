# SRP - Single Responsibility Principle
class Process:
    # maneira incoerente de fazer o processo
    def handle(self, username: str, password:  str) -> None:
        if isinstance(username, str) and isinstance(password, str):
            print('Acessando o banco de dados...')
            print('Verificando existência do usuário...')
            print('Cadastro de usuários realizado com sucesso!')
        else:
            raise Exception('Dados Inválidos!')
        
    # maneira coerente de fazer o processo
    def __verify_input_data(self, username: str, password: str) -> bool:
        return isinstance(username, str) and isinstance(password, str)

    def __verify_input_in_database(self, username: str) -> None:
        print('Acessando o banco de dados ...')
        print('Verificando a existência do usuário ...')

    def __insert_new_user(self, username: str, password: str) -> None:
        print('Cadastro de usuarios realizado com sucesso ...')

    def __raise_error(self, message: str) -> Exception:
        raise Exception(message)