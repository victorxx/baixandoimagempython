import requests
import os


def ligar():
        url='https://cdn.awsli.com.br/600x1000/2647/2647048/produto/288262303/azl-2-9nm1m8gzbj.jpg'

        vai=os.path.join(os.path.expanduser('~'),'Desktop/pasta')
        nomecompleto='vai.png'
        completo=os.path.join(vai,nomecompleto)
        buscar=requests.get(url)
        if buscar.status_code == 200:
            print('ok foi')
            with open(completo,'wb') as f:
                f.write(buscar.content)
                print('escrevendo.....')

        

try:
     ligar()
     print('ok foi....')
except:
     print('ok deu algo errado....')
