import matplotlib.pyplot as plt

nota= [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
aluno= [f"julia{nota[0]}", f"manu{nota[1]}", f"bia{nota[2]}", f"ana{nota[3]}", f"sofia{nota[4]}", f"felipe{nota[5]}", f"bruno{nota[6]}", f"brayan{nota[7]}", f"milly{nota[8]}", f"julio{nota[9]}" ]

plt.scatter(aluno,nota)
plt.title("nota do aluno")

plt.show()