"""Check completeness of a ClaraVeil data export package."""
from dataclasses import dataclass, field

REQUIRED_SECTIONS = ("profile", "consents", "documents", "audit_log")

@dataclass
class ExportPackage:
    subject_id: str
    sections: dict = field(default_factory=dict)  # name -> list of records

def missing_sections(package, required=REQUIRED_SECTIONS):
    """Required sections absent or empty."""
    return [s for s in required if not package.sections.get(s)]

def section_counts(package):
    return {name: len(records) for name, records in sorted(package.sections.items())}

def is_complete(package, required=REQUIRED_SECTIONS):
    return not missing_sections(package, required)

def completeness_report(package, required=REQUIRED_SECTIONS):
    missing = missing_sections(package, required)
    counts = section_counts(package)
    present = [s for s in required if s not in missing]
    return {
        "subject_id": package.subject_id,
        "complete": not missing,
        "missing": missing,
        "present": present,
        "counts": counts,
        "total_records": sum(counts.values()),
        "coverage": round(len(present) / len(required), 4) if required else 1.0,
    }
