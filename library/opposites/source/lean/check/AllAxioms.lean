import AMTO.Ch113_127
import AMTO.Ch14
import AMTO.Ch15_17
import AMTO.Ch18
import AMTO.Ch20
import AMTO.Ch20b
import AMTO.Ch20c
import AMTO.Ch21
import AMTO.Ch22
import AMTO.Ch23a
import AMTO.Ch23b
import AMTO.Ch25a
import AMTO.Ch25b
import AMTO.Ch27
import AMTO.Ch28
import AMTO.Ch29
import AMTO.Ch30_34
import AMTO.Ch35_38
import AMTO.Ch41_42
import AMTO.Ch43
import AMTO.Ch44_45
import AMTO.Ch45_49
import AMTO.Ch51
import AMTO.Ch53_54
import AMTO.Ch55
import AMTO.Ch56_58
import AMTO.Ch59_60
import AMTO.Ch62_64
import AMTO.Ch65_68
import AMTO.Ch68b_70
import AMTO.Ch68c
import AMTO.Ch69
import AMTO.Ch69b
import AMTO.Ch71_73
import AMTO.Ch72
import AMTO.Ch75_77
import AMTO.Ch78_80
import AMTO.Ch82_93
import AMTO.Part1
import AMTO.PhaseLine

open Lean Elab Command in
#eval show CommandElabM Unit from do
  let env ← getEnv
  let mut bad : Array (Name × Name) := #[]
  let mut count := 0
  for (n, _) in env.constants.toList do
    if (`AMTO).isPrefixOf n && !n.isInternal then
      count := count + 1
      let axs ← liftCoreM (Lean.collectAxioms n)
      for a in axs do
        if a != ``propext && a != ``Classical.choice && a != ``Quot.sound then
          bad := bad.push (n, a)
  logInfo (toString s!"checked {count} AMTO declarations; non-standard axioms: {bad.size} {bad.toList.take 10}")
