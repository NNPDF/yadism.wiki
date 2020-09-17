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
- [ ] Heavy Quark Mass Scheme (Pole, MSbar) (Maybe take a glimpse at [arXiv:2009.07763](https://arxiv.org/abs/2009.07763)
- [ ] QED corrections (electroweak) - see https://github.com/N3PDF/yadism/issues/74
  - do we?
  - if yes: speak with Christopher
- [ ] IntrinsicCharm
- [ ] polarization

- [ ] sigma level
  - maybe related to sigma (full cross section) rather than structure functions
  - Z propagator corrections
  - projectile
  - target
  - maybe add `sigma_red = F_2 -y^2/(1+(1-y)^2) F_L` as this is (I think) done by experimentalists (see https://arxiv.org/abs/1603.09628 or https://arxiv.org/abs/1804.01019)

## to be understood
from the theory dictionary:
- `global_nx`
- `EScaleVar`
  - probably: `ExcludeScaleVariations`

# Orders
- NNLO
- N3LO

# not in `yadism`
- Semi Inclusive Annihilation (SIA)
- Small-x resummation / HELL
