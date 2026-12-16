from pathlib import Path
import re
q=Path('tmp/pdfs/txt')
a=(q/'007.txt').read_text().split('Vol. 1')[0].strip().split('\n',1)[1]
b=(q/'008.txt').read_text().split('Physical Kinetics\n')[1].split('November 1978')[0]
def par(s):return re.sub('(?<!\n)\n(?!\n)',' ',s.strip())
a=par(a).replace('Tuis',r'\lead{This}').replace('Course of Theoretical Physics',r'\emph{Course of Theoretical Physics}').replace('entire Course',r'entire \emph{Course}').replace('theory. .','theory.')
b=par(b).replace('5,9','5, 9').replace('L. P.-Gor’kov',"L. P. Gor'kov").replace('Relativistic Quantum Theory',r'\emph{Relativistic Quantum Theory}').replace('Quantum Electrodynamics',r'\emph{Quantum Electrodynamics}')
a=r'''% Source PDF 7
\frontchapter{Preface}
\origpage{ix}%
'''+a+r'''

\begin{center}
\begin{tabular}{@{}rl@{}}
Vol. 1 & \emph{Mechanics}\\
Vol. 2 & \emph{The Classical Theory of Fields}\\
Vol. 3 & \emph{Quantum Mechanics (Non-Relativistic Theory)}\\
Vol. 4 & \emph{Quantum Electrodynamics} (formerly \emph{Relativistic Quantum Theory})\\
Vol. 5 & \emph{Statistical Physics}, Part 1\\
Vol. 6 & \emph{Fluid Mechanics}\\
% Source PDF 8
Vol. 7 & \origpage{x}\emph{Theory of Elasticity}\\
Vol. 8 & \emph{Electrodynamics of Continuous Media}\\
Vol. 9 & \emph{Statistical Physics}, Part 2\\
Vol. 10 & \emph{Physical Kinetics}
\end{tabular}
\end{center}

'''+b+r'''

\bigskip
\noindent\emph{November 1978}\hfill
\begin{tabular}[t]{l@{}}E. M. \textsc{Lifshitz}\\ L. P. \textsc{Pitaevskii}\end{tabular}
'''
Path('preface.tex').write_text(a)
