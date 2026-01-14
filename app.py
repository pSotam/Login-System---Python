import customtkinter as ctk

#Lista de usuários
usuarios = {'jhonatan':'123456',
            'admin':'admin123',
            'pietro':'pietro123'}

#Configuração da aparência
ctk.set_appearance_mode('dark')

#Criação das funcionalidades
def validar_login():
    user = campoUser.get()
    senha = campoSenha.get()

    #Verificar se o usuário é jhonatan e a senha 123456
    if(user in usuarios and usuarios[user] == senha):
        campoFeedback.configure(text='Login feito com sucesso!',text_color='white')
    else:
        campoFeedback.configure(text='Senha ou Usuário incorreto*',text_color='red')

#Criação da Janela principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')

#Criação dos Campos
#Label - Nomeia a função do campo onde escreve, ex "usuário"
labelUser = ctk.CTkLabel(app,text='Usuário:')
labelUser.pack(pady=10)

#Entry - Campo onde escreve, ex: onde coloca a senha
campoUser = ctk.CTkEntry(app,placeholder_text='Digite seu usuário')
campoUser.pack(pady=10)

labelSenha = ctk.CTkLabel(app,text='Senha:')
labelSenha.pack(pady=10)

campoSenha = ctk.CTkEntry(app,placeholder_text='Digite sua Senha',show='*')
campoSenha.pack(pady=10)
#Button - Botão final
botao = ctk.CTkButton(app,text='Login',command=validar_login)
botao.pack(pady=10)

#Campo feedback de login
campoFeedback = ctk.CTkLabel(app,text='')
campoFeedback.pack(pady=10)

#iniciar aplicação
app.mainloop()
