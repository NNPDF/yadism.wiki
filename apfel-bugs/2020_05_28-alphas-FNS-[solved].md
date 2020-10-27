- alpha_s order
```Fortran
c      if(MassScheme(1:3).eq."FFN".and.ProcessDIS.eq."NC")then
c      if(MassScheme(1:3).eq."FFN")then
         iptbkp = ipt
         call SetPerturbativeOrder(max(0,ipt-1))
         as(1) = a_QCD(mu2as)
         call SetPerturbativeOrder(iptbkp)
c      else
c         as(1) = a_QCD(mu2as)
c      endif
```

*SOLUTION:* just use the second statement **always**