# Scientific selection criteria

The public workflow preserves the article behavior. Non-rotating MIST analyses use `v/vcrit = 0`. HR-track readers retain the existing `skip_first=200` behavior, while several temporal analyses use `star_age > 1e6` years. These are not physically interchangeable.

The relation between the 200-row removal and EEP 202 may include an indexing offset and requires a human scientific decision. Low-mass tracks can still contain pre-ZAMS points after an age cut; retained points must not automatically be described as ZAMS. No selection was changed merely to make execution succeed.
