"""Prove conservative bounds by rational arithmetic. Then do a grid check."""
from fractions import Fraction as F
from math import factorial,pi,sin

def certify():
    # 3 < pi < 22/7 via Machin's formula and alternating series.
    def atan(q,n):
        return sum((-1)**j*q**(2*j+1)/(2*j+1) for j in range(n))
    assert 3<16*atan(F(1,5),4)-4*atan(F(1,239),5)
    assert 16*atan(F(1,5),5)-4*atan(F(1,239),4)<F(22,7)
    assert sum(F(6**j,factorial(j)) for j in range(15))>400
    a=F(1,4)
    M=F(9,8)
    D=F(504,1000)
    H=F(178,100)
    assert D*D>F(65,256)
    assert H*H>F(22,7)*F(400**2+1,400**2-1)
    z=F(399,401)
    i2low=z/2
    i1low=F(2,5)
    i1high=F(2,5)/z
    err=a**3*M*M*D*H/(1-(a*M)**2)
    plus=a/2*(i2low+i1low/8)-err
    minus=a/2*(-i2low+i1high/8)+err
    assert err<F(193,10000)
    assert plus>F(49,1000) and minus<-F(36,1000)
    assert (plus-minus)/2>F(425,10000)
    print("rigorous contact-moment bounds",plus,minus)
    print("one-shot fusion gap exceeds 0.0425")

def check_grid(sign,n,m=8):
    # Real, even angular series. Keep coefficients of exp(i*k*theta)
    # for k >= 0. Radial differences use coefficients at face midpoints.
    x=[j/n for j in range(n+1)]
    K=2*pi
    def layer(t):
        return (sign*sin(2*pi*t)+sin(pi*t)/8)/4
    edge=[layer((i+.5)/n) for i in range(n)]
    center=[layer(t) for t in x]
    zero=[0.]*(n+1)
    u=[x]+[zero]*(m+1)
    for iteration in range(22):
        w=[]
        for k in range(m+1):
            v=u[abs(k-1)]
            z=u[k+1]
            diagonal=2+(K*k/n)**2
            rhs=[0.]*(n+1)
            lower=[0.]*(n+1)
            old=0.
            for j in range(n):
                flux=edge[j]*(v[j+1]-v[j]+z[j+1]-z[j])/2
                if j:
                    y=flux-old-center[j]*(K/n)**2*k*((k-1)*v[j]+(k+1)*z[j])/2
                    lower[j]=1/(diagonal-lower[j-1])
                    rhs[j]=(y+rhs[j-1])*lower[j]
                old=flux
            rhs[n]=float(k==0)
            for j in reversed(range(1,n)):
                rhs[j]+=lower[j]*rhs[j+1]
            w.append(rhs)
        u=w+[zero]
    mass=n*(u[0][1]+edge[0]*u[1][1])
    projection=n*(u[1][1]+edge[0]*(u[0][1]+u[2][1])/2)
    return mass,projection/mass

if __name__=='__main__':
    certify()
    old=None
    for n in (64,128,256):
        jt,qt=check_grid(1,n)
        jr,qr=check_grid(-1,n)
        print("grid",n,"throughputs",jt,jr,"mean cosines",qt,qr)
        assert .71<jt<=1 and abs(jt-jr)<1e-8
        assert qt>.049 and qr<-.036
        if old:
            assert max(abs(a-b) for a,b in zip((jt,qt,qr),old))<.001
        old=jt,qt,qr
