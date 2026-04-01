import { useState } from "react";
import { buildExportBundle, exportBundleToCsv, exportBundleToJson } from "../lib/export";
import type { ComplianceObligation, GovernmentContract, POAandM } from "../types/ontology";

const SAMPLE_CONTRACTS: GovernmentContract[] = [];
const SAMPLE_OBLIGATIONS: ComplianceObligation[] = [];
const SAMPLE_POAMS: POAandM[] = [];

export function ExportPage() {
  const [format, setFormat] = useState<"json" | "csv">("json");
  const bundle = buildExportBundle(SAMPLE_CONTRACTS, SAMPLE_OBLIGATIONS, SAMPLE_POAMS);
  const preview = format === "json" ? exportBundleToJson(bundle) : exportBundleToCsv(bundle);

  return (
    <section className="stack-lg">
      <div className="hero-card">
        <div>
          <p className="eyebrow">SPRS-Oriented Export</p>
          <h2>Generate compliance status output</h2>
          <p className="lede">Use JSON for systems and CSV for spreadsheet-driven government submission prep.</p>
        </div>
        <div className="segmented">
          <button className={format === "json" ? "segment active" : "segment"} onClick={() => setFormat("json")} type="button">
            JSON
          </button>
          <button className={format === "csv" ? "segment active" : "segment"} onClick={() => setFormat("csv")} type="button">
            CSV
          </button>
        </div>
      </div>

      <div className="panel">
        <div className="panel-header">
          <h3>Preview</h3>
          <p>Wire this page to live OSDK queries before using it for operational export.</p>
        </div>
        <pre className="code-panel">{preview}</pre>
      </div>
    </section>
  );
}

