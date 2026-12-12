import Lake
open Lake DSL

package ym2d_higgs_screening_freezing where
  moreLeanArgs := #["-DwarningAsError=true"]

@[default_target]
lean_lib YM2DHiggsScreeningFreezing where
  roots := #[`YM2DHiggsScreeningFreezing]
