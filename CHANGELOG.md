# Changelog

## 0.1.0 — 2026-07-09

Initial release.

- Wraps **swisseph-rs 0.1.0** (C Swiss Ephemeris 2.10.03 semantics,
  api-surface rev `14a1df68`)
- Covers: `calc`/`calc_ut`, `calc_pctr`, `fixstar2`/`fixstar2_ut`/`fixstar2_mag`,
  `houses`/`houses_ex`/`house_pos`, `get_ayanamsa_ut`/`get_ayanamsa_ex`,
  `pheno_ut`, `rise_trans`, `nod_aps_ut`, `sol_eclipse_when_glob`/
  `sol_eclipse_where`/`sol_eclipse_when_loc`, `lun_eclipse_when`/
  `lun_eclipse_when_loc`, `solcross_ut`/`mooncross_ut`/`mooncross_node_ut`,
  `get_orbital_elements`, `heliacal_ut`/`heliacal_pheno_ut`/`vis_limit_mag`,
  `azalt`/`azalt_rev`/`refrac`, `julday`/`revjul`/`utc_to_jd`/
  `jdet_to_utc`/`day_of_week`/`date_conversion`/`delta_t`, `split_degrees`/
  `degnorm`/`difdegn`/`difdeg2n`/`radnorm`/`difrad2n`/`cotrans`/`cotrans_sp`,
  `sidereal_time`, `cs2degstr`/`cs2timestr`/`cs2lonstr`/`cs2latstr`
- Stateless, GIL-releasing design: all configuration via frozen
  `EphemerisConfig`, all methods safe for concurrent `ThreadPoolExecutor` use
- Full `.pyi` stubs with `py.typed` marker
- Moshier, Swiss, and JPL ephemeris backends supported
