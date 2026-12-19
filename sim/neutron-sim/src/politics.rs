//! Deterministic geopolitical simulation for Project Neutron's three Great Empires,
//! twelve internal power blocs, five minor regional branches, and the Harmonic Strain index.
//!
//! Zero heap churn in hot ticks; fixed 17x17 inter-bloc hostility matrix with explicit seeding.

use serde::{Deserialize, Serialize};

use crate::balance::FactionsConfig;

/// Deterministic, zero-dependency 64-bit PRNG for bit-identical replay across platforms (D-003).
/// Stores state as `(lo, hi)` `u32` halves so TOML/JSON serializers (which cap integers at `i64::MAX`)
/// never reject high-bit PRNG states during `SavedData` snapshot encoding.
#[derive(Debug, Clone, Copy, Serialize, Deserialize)]
pub struct SplitMix64 {
    state_lo: u32,
    state_hi: u32,
}

impl SplitMix64 {
    pub const fn new(seed: u64) -> Self {
        Self {
            state_lo: seed as u32,
            state_hi: (seed >> 32) as u32,
        }
    }

    pub fn next_u64(&mut self) -> u64 {
        let cur = (self.state_lo as u64) | ((self.state_hi as u64) << 32);
        let next = cur.wrapping_add(0x9e37_79b9_7f4a_7c15);
        self.state_lo = next as u32;
        self.state_hi = (next >> 32) as u32;
        let mut z = next;
        z = (z ^ (z >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
        z ^ (z >> 31)
    }

    /// Uniform float in `[0.0, 1.0)`.
    pub fn next_f32(&mut self) -> f32 {
        ((self.next_u64() >> 40) as f32) / ((1u32 << 24) as f32)
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
#[repr(u8)]
pub enum EmpireId {
    /// Human 40K Gothic-Industrial Overworld Surface Metropolises (`Y = 63..130`).
    SolisFerrum = 0,
    /// Dwarven Runic-Brass Mountains & Underground Sanctuary Holds (`Y = -64..140`).
    KarazGrom = 1,
    /// High Elven Mystical Arcane Floating Sky-Cities (`Y = 180..320`).
    AethelVael = 2,
    /// Minor branches & independent frontier actors.
    Independent = 3,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
#[repr(u8)]
pub enum PowerBlocId {
    // Imperium of Solis-Ferrum (Human — 40K Gothic-Industrial)
    HighAdmiralty = 0,
    OrdoManufactorum = 1,
    ScholasticaArcana = 2,
    GildedSyndicates = 3,
    // Karaz-Grom Confederation (Dwarven — Mountains & Underground Mega-Drills)
    DeepBoreDelvers = 4,
    AnvilLords = 5,
    AmberKegGuild = 6,
    IronOathKeepers = 7,
    // Aethel-Vael Dominion (High Elven — Arcane Floating Sky-Cities)
    AstralLeyWardens = 8,
    GrandArcaneCollegium = 9,
    SolarielSkyArmada = 10,
    SylphVeilEnvoys = 11,
    // Minor Factions & Frontier Wildcards
    SylvanariCanopy = 12,
    FreeHumanBaronies = 13,
    DwarvenHillHolds = 14,
    CloudReaverCorsairs = 15,
    StratosCaravans = 16,
}

impl PowerBlocId {
    pub const COUNT: usize = 17;

    pub const ALL: [PowerBlocId; Self::COUNT] = [
        Self::HighAdmiralty,
        Self::OrdoManufactorum,
        Self::ScholasticaArcana,
        Self::GildedSyndicates,
        Self::DeepBoreDelvers,
        Self::AnvilLords,
        Self::AmberKegGuild,
        Self::IronOathKeepers,
        Self::AstralLeyWardens,
        Self::GrandArcaneCollegium,
        Self::SolarielSkyArmada,
        Self::SylphVeilEnvoys,
        Self::SylvanariCanopy,
        Self::FreeHumanBaronies,
        Self::DwarvenHillHolds,
        Self::CloudReaverCorsairs,
        Self::StratosCaravans,
    ];

    pub const fn empire(self) -> EmpireId {
        match self {
            Self::HighAdmiralty
            | Self::OrdoManufactorum
            | Self::ScholasticaArcana
            | Self::GildedSyndicates => EmpireId::SolisFerrum,
            Self::DeepBoreDelvers
            | Self::AnvilLords
            | Self::AmberKegGuild
            | Self::IronOathKeepers => EmpireId::KarazGrom,
            Self::AstralLeyWardens
            | Self::GrandArcaneCollegium
            | Self::SolarielSkyArmada
            | Self::SylphVeilEnvoys => EmpireId::AethelVael,
            Self::SylvanariCanopy
            | Self::FreeHumanBaronies
            | Self::DwarvenHillHolds
            | Self::CloudReaverCorsairs
            | Self::StratosCaravans => EmpireId::Independent,
        }
    }

    pub const fn display_name(self) -> &'static str {
        match self {
            Self::HighAdmiralty => "High Admiralty (Civitas Bastionis)",
            Self::OrdoManufactorum => "Ordo Manufactorum (Ferrum-Sanctum)",
            Self::ScholasticaArcana => "Scholastica Arcana (Vespera-Claustrum)",
            Self::GildedSyndicates => "Gilded Syndicates (Portus Aurelia)",
            Self::DeepBoreDelvers => "Deep-Bore Delvers (Khaz-Vorgrim)",
            Self::AnvilLords => "Anvil-Lords (Karaz-Brimm)",
            Self::AmberKegGuild => "Amber-Keg Guild (Barak-Gildur)",
            Self::IronOathKeepers => "Iron Oath-Keepers (Karak-Thrund)",
            Self::AstralLeyWardens => "Astral Ley-Wardens (Selen-Aethelis)",
            Self::GrandArcaneCollegium => "Grand Arcane Collegium (Lumen-Thaloria)",
            Self::SolarielSkyArmada => "Solariel Sky-Armada (Vael-Sorya)",
            Self::SylphVeilEnvoys => "Sylph-Veil Envoys (Cael-Miriel)",
            Self::SylvanariCanopy => "Sylvanari Canopy (Thal-Veyra)",
            Self::FreeHumanBaronies => "Free Human Baronies (Valkenmark)",
            Self::DwarvenHillHolds => "Dwarven Hill-Holds (Grim-Delve)",
            Self::CloudReaverCorsairs => "Cloud-Reaver Corsairs (Rust-Perch)",
            Self::StratosCaravans => "Stratos-Caravans",
        }
    }

    pub fn from_key(key: &str) -> Option<Self> {
        match key {
            "high_admiralty" => Some(Self::HighAdmiralty),
            "ordo_manufactorum" => Some(Self::OrdoManufactorum),
            "scholastica_arcana" => Some(Self::ScholasticaArcana),
            "gilded_syndicates" => Some(Self::GildedSyndicates),
            "deep_bore_delvers" => Some(Self::DeepBoreDelvers),
            "anvil_lords" => Some(Self::AnvilLords),
            "amber_keg_guild" => Some(Self::AmberKegGuild),
            "iron_oath_keepers" => Some(Self::IronOathKeepers),
            "astral_ley_wardens" => Some(Self::AstralLeyWardens),
            "grand_arcane_collegium" => Some(Self::GrandArcaneCollegium),
            "solariel_sky_armada" => Some(Self::SolarielSkyArmada),
            "sylph_veil_envoys" => Some(Self::SylphVeilEnvoys),
            "sylvanari_canopy" => Some(Self::SylvanariCanopy),
            "free_human_baronies" => Some(Self::FreeHumanBaronies),
            "dwarven_hill_holds" => Some(Self::DwarvenHillHolds),
            "cloud_reaver_corsairs" => Some(Self::CloudReaverCorsairs),
            "stratos_caravans" => Some(Self::StratosCaravans),
            _ => None,
        }
    }
}

fn sanitize_clamp(v: f32, lo: f32, hi: f32, fallback: f32) -> f32 {
    if v.is_finite() {
        v.clamp(lo, hi)
    } else {
        fallback.clamp(lo, hi)
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct PoliticsSim {
    /// Symmetric inter-bloc hostility/affinity matrix in `[-1000, 1000]`.
    pub relations: [[i16; PowerBlocId::COUNT]; PowerBlocId::COUNT],
    /// Planetary ley-vein strain `[0.0, max_strain]` driven by Khaz-Vorgrim mega-drills vs Elven stabilization.
    pub harmonic_strain: f32,
    pub max_strain: f32,
    pub crisis_threshold: f32,
    pub drill_pressure_per_hour: f32,
    pub elven_stabilize_per_hour: f32,
    pub harmonic_bore_crisis_active: bool,
    pub active_border_skirmishes: u32,
}

impl PoliticsSim {
    pub fn from_config(cfg: &FactionsConfig) -> Self {
        let mut relations = [[0i16; PowerBlocId::COUNT]; PowerBlocId::COUNT];
        for a in PowerBlocId::ALL {
            for b in PowerBlocId::ALL {
                let val = if a == b {
                    1000
                } else if a == PowerBlocId::CloudReaverCorsairs
                    || b == PowerBlocId::CloudReaverCorsairs
                {
                    -450
                } else if a.empire() == b.empire() && a.empire() != EmpireId::Independent {
                    350
                } else if a == PowerBlocId::StratosCaravans || b == PowerBlocId::StratosCaravans {
                    120
                } else {
                    0
                };
                relations[a as usize][b as usize] = val;
            }
        }
        for ov in &cfg.hostility_override {
            if let (Some(a), Some(b)) = (PowerBlocId::from_key(&ov.a), PowerBlocId::from_key(&ov.b))
            {
                if a == b {
                    continue;
                }
                let clamped = ov.relation.clamp(-1000, 1000) as i16;
                relations[a as usize][b as usize] = clamped;
                relations[b as usize][a as usize] = clamped;
            }
        }

        let max_strain = sanitize_clamp(cfg.harmonic_strain.max_strain, 0.2, 1.0, 1.0);
        let initial_strain = sanitize_clamp(cfg.harmonic_strain.initial, 0.0, max_strain, 0.25);
        let threshold = sanitize_clamp(cfg.harmonic_strain.crisis_threshold, 0.1, max_strain, 0.55);
        let mut sim = Self {
            relations,
            harmonic_strain: initial_strain,
            max_strain,
            crisis_threshold: threshold,
            drill_pressure_per_hour: sanitize_clamp(cfg.harmonic_strain.drill_pressure_per_hour, 0.0, 0.5, 0.004),
            elven_stabilize_per_hour: sanitize_clamp(cfg.harmonic_strain.elven_stabilize_per_hour, 0.0, 0.5, 0.003),
            harmonic_bore_crisis_active: initial_strain >= threshold,
            active_border_skirmishes: 0,
        };
        sim.recompute_skirmish_count();
        sim
    }

    pub fn relation(&self, a: PowerBlocId, b: PowerBlocId) -> i16 {
        self.relations[a as usize][b as usize]
    }

    pub fn shift_relation(&mut self, a: PowerBlocId, b: PowerBlocId, delta: i16) {
        if a == b {
            return;
        }
        let cur = self.relations[a as usize][b as usize] as i32;
        let next = (cur + delta as i32).clamp(-1000, 1000) as i16;
        self.relations[a as usize][b as usize] = next;
        self.relations[b as usize][a as usize] = next;
    }

    /// Advance macro geopolitical state by `hours` (e.g. `1.0` per macro hour tick).
    pub fn step_hours(&mut self, hours: f32, drill_activity: f32, elven_calm: f32) {
        if !hours.is_finite() || hours <= 0.0 {
            return;
        }
        let h = hours.clamp(0.0, 24.0);
        let d = sanitize_clamp(drill_activity, 0.0, 2.0, 1.0);
        let e = sanitize_clamp(elven_calm, 0.0, 2.0, 1.0);
        let upper = sanitize_clamp(self.max_strain, 0.2, 1.0, 1.0);
        let cur = sanitize_clamp(self.harmonic_strain, 0.05, upper, 0.25);
        let net = (self.drill_pressure_per_hour * d - self.elven_stabilize_per_hour * e) * h;
        // Mean-revert gently near upper/lower extremes so long servers oscillate organically.
        let relief = if cur > upper * 0.78 {
            -0.015 * h
        } else if cur < 0.22 {
            0.008 * h
        } else {
            0.0
        };
        self.harmonic_strain = sanitize_clamp(cur + net + relief, 0.05, upper.min(0.98), cur);
        self.harmonic_bore_crisis_active = self.harmonic_strain >= self.crisis_threshold;

        let step_units = h.round().max(1.0) as i16;
        if self.harmonic_bore_crisis_active {
            self.shift_relation(
                PowerBlocId::DeepBoreDelvers,
                PowerBlocId::AstralLeyWardens,
                -3_i16.saturating_mul(step_units),
            );
            self.shift_relation(
                PowerBlocId::IronOathKeepers,
                PowerBlocId::SolarielSkyArmada,
                -2_i16.saturating_mul(step_units),
            );
        } else {
            self.shift_relation(
                PowerBlocId::DeepBoreDelvers,
                PowerBlocId::AstralLeyWardens,
                step_units,
            );
        }
        self.recompute_skirmish_count();
    }

    fn recompute_skirmish_count(&mut self) {
        let mut count = 0u32;
        for i in 0..PowerBlocId::COUNT {
            for j in (i + 1)..PowerBlocId::COUNT {
                if self.relations[i][j] <= -500 {
                    count += 1;
                }
            }
        }
        self.active_border_skirmishes = count;
    }

    /// Deterministic FNV-1a state hash for soak parity.
    pub fn state_hash(&self) -> u64 {
        let mut h: u64 = 0xcbf2_9ce4_8422_2325;
        let mix = |h: &mut u64, v: u64| {
            *h ^= v;
            *h = h.wrapping_mul(0x0000_0100_0000_01b3);
        };
        mix(&mut h, self.harmonic_strain.to_bits() as u64);
        mix(&mut h, self.active_border_skirmishes as u64);
        for row in &self.relations {
            for &v in row {
                mix(&mut h, (v as u16) as u64);
            }
        }
        h
    }
}
