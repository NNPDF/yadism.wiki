# Features
- [x] Heavy Flavours
- [x] Scale Variations
- [x] TMC
- [x] FNS
  - [x] go beyond 3 flavours
  - [x] DampingFONLL
  - [ ] MaxNfPdf
- [x] F2total
- [x] charged current (W+/-)
- [ ] Heavy Quark Mass Scheme (Pole, MSbar) (Maybe take a glimpse at [arXiv:2009.07763](https://arxiv.org/abs/2009.07763))
- [ ] Intrinsic Charm
- [ ] Target nucleon
- [ ] sigma
  - maybe add `sigma_red = F_2 -y^2/(1+(1-y)^2) F_L` as this is (I think) done by experimentalists (see https://arxiv.org/abs/1603.09628 or https://arxiv.org/abs/1804.01019)
  - remember that NC and CC have weights on two different levels (NC are already accounted in SF, CC not)

## to be understood
from the theory dictionary:
- `global_nx`
- `EScaleVar`
  - probably: `ExcludeScaleVariations`

# Orders
- NNLO
- N3LO

# future wish list (which *might* be implemented in the future)
- polarized structure functions

# not in `yadism`
- Semi Inclusive Annihilation (SIA)
- Small-x resummation / HELL
