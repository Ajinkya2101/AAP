"""Typed settings from the environment / .env (plan section 14)."""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    # runtime switches
    adapter: Literal["ebs_mock"] = "ebs_mock"
    llm_backend: Literal["vllm", "stub"] = "stub"
    dev_reload: bool = False
    log_level: str = "INFO"

    # databases
    aap_dsn: str = "postgresql://aap_app:aap_app@localhost:5432/aap"
    aap_owner_dsn: str = "postgresql://aap_owner:aap_owner@localhost:5432/aap"
    ebs_owner_dsn: str = "postgresql://ebs_owner:ebs_owner@localhost:5432/ebs"
    ebs_ro_dsn: str = "postgresql://apps_ro:apps_ro@localhost:5432/ebs"
    ebs_intf_dsn: str = "postgresql://apps_intf:apps_intf@localhost:5432/ebs"

    # mock EBS
    seed: int = 42
    seed_scale: Literal["small", "default", "large"] = "default"
    seed_anchor_date: date = date(2026, 9, 28)   # business "today" of the mock EBS data
    ebs_import_delay_min: float = 1.0
    ebs_import_delay_max: float = 10.0

    # LLM
    vllm_base_url: str = "http://vllm:8000/v1"
    vllm_api_key: str = "local"
    extract_model: str = "qwen2.5-vl-7b"
    choice_model: str = "qwen2.5-vl-7b"
    extract_model_repo: str = "Qwen/Qwen2.5-VL-7B-Instruct"
    choice_model_repo: str = "Qwen/Qwen3-8B"
    embed_model: str = "BAAI/bge-m3"
    embed_model_dir: Path = Path("/models/bge-m3")   # ONNX export (onnx/model.onnx + tokenizer.json)
    embed_enabled: bool = True                       # False: GL similarity uses RapidFuzz only
    embed_threads: int = 8
    llm_timeout_seconds: float = 180.0
    llm_max_images_per_request: int = 4     # also vLLM's --limit-mm-per-prompt (docker-compose.yml)
    # Generation. Temperature 0 = the same answer for the same document (and what the eval gates assume).
    llm_temperature: float = 0.0
    extract_max_tokens: int = 4096          # per extraction request; an answer cut off here fails the document
    choice_max_tokens: int = 300            # per choice request (mapping, line pairing, GL coding)
    extract_max_text_chars_per_page: int = 12000   # text layer sent with a page; the rest is dropped
    page_render_dpi: int = 200              # PDF page images for the vision model
    embed_max_tokens: int = 128             # invoice line texts are short

    # files
    filestore_dir: Path = Path("/data/filestore")
    truth_dir: Path | None = None
    max_upload_mb: int = 25
    # Testing only: a manual upload (UI or API) of a file that was already uploaded makes a new
    # document and runs the pipeline again instead of pointing to the first one. Keep False in prod.
    allow_duplicate_uploads: bool = False

    # agents
    match_auto_accept: float = 0.80
    match_margin: float = 0.15
    gl_sim_auto: float = 0.90
    # Exact-history GL: take the account without review when this share of at least
    # GL_EXACT_MIN past lines with the same text agree (history contains miscodings, plan 3.5).
    gl_exact_auto: float = 0.90
    gl_exact_min: int = 3
    # Chart of accounts layout (aap.common.coa). Segment numbers are 1-based. Mock: 01-510-6420-0000
    # (4 segments, "-", company 1, cost center 2, natural account 3). Krispy Kreme: 8 segments joined
    # by "." (e.g. 10.20.00110.61210.00000.000.00.000); company 1, store / cost center 3 and natural
    # account 4 are assumptions until Vikram confirms the segment meanings (R2.2).
    gl_segment_count: int = 4
    gl_segment_separator: str = "-"
    gl_company_segment: int = 1
    gl_cost_center_segment: int = 2
    gl_natural_account_segment: int = 3

    # Oracle-ready JSON (pipeline/oracle_json.py)
    # How the terms date is set when the supplier site does not say (AP_SUPPLIER_SITES_ALL.TERMS_DATE_BASIS):
    # Invoice = invoice date, Invoice Received = the day the document arrived, System = today.
    terms_date_basis: Literal["Invoice", "Invoice Received", "Goods Received", "System"] = "Invoice"
    # Where the invoice's payment terms come from. printed: the terms printed on the invoice (or its due
    # date), the site default when nothing is printed. site_default: always the supplier site's terms,
    # as Krispy Kreme's AP keys them (see aap.clientdata.history); a printed difference is noted.
    terms_source: Literal["printed", "site_default"] = "printed"
    # KK -> target instance value map (aap.mapping.instance): a CSV of kind,source,target rows. Unset
    # = the target instance uses the same values (supplier numbers, site codes, terms, accounts).
    instance_map_file: Path | None = None

    # Two controls for a client whose data lacks what they compare against (both: fail = the default).
    # PO_NOT_FOUND: a printed PO number that is not a PO in Oracle, from a supplier that does not require
    # POs. fail = review (PO_NOT_OPEN); reference = a warning, the number is the buyer's reference and the
    # invoice goes the non-PO way. For a non-PO scope (Krispy Kreme: non-PO invoices, open with Vikram B-9).
    po_not_found: Literal["fail", "reference"] = "fail"
    # BANK_NOT_ON_FILE: printed bank details while the supplier has no bank account on file at all.
    # fail = review (BANK_CHANGE); warn = a warning, for a supplier master delivered without its bank
    # accounts (IBY_EXT_BANK_ACCOUNTS, B-6). A bank-change notice and a differing account still fail.
    bank_not_on_file: Literal["fail", "warn"] = "fail"
    # LINE_KEYING: the lines of the Oracle invoice of a non-PO invoice. printed = one Oracle line per
    # printed line; summary = the lines the supplier's AP clerk would key, learnt from its last keyed
    # invoices (Krispy Kreme: one ITEM line for the whole amount; tax on its own line only for a supplier
    # keyed that way). The printed lines stay on the document; GL coding, adapter B and the JSON use the
    # keyed lines (agents/tools/keying.py).
    line_keying: Literal["printed", "summary"] = "printed"
    keying_history_invoices: int = 20

    # Adapter B (PLAN-MODEL-JSON, aap.decide): the model writes the Oracle fields of a non-PO invoice from
    # its printed values and a context pack. off = today's pipeline (system S0); shadow = ask the model
    # and record where it differs from the code, change nothing; apply = its line accounts are used,
    # every disagreement with the code goes to review (S1 with the base model, S2 with the adapter).
    decide_mode: Literal["off", "shadow", "apply"] = "off"
    decide_model: str = "qwen2.5-vl-7b"              # S1: the base model; S2: DECIDE_ADAPTER_MODEL
    decide_adapter_model: str = "qwen2.5-vl-7b-kk-decide"   # vLLM LoRA slot (docker-compose.lora.yml)
    decide_max_tokens: int = 1500

    # worker
    # At start, jobs left `doing` by a crashed worker go back to `todo`. Only correct with one
    # worker process: switch off before running several worker replicas.
    worker_recover_on_start: bool = True

    # pipeline
    invoice_source: str = "AAP"
    # GL date: invoice_date = the invoice date when its AP period is open, otherwise today;
    # today = always today (the EBS Invoice Workbench default).
    gl_date_policy: Literal["invoice_date", "today"] = "invoice_date"
    text_quality_threshold: float = 0.60
    invoice_max_age_days: int = 365
    amount_tolerance: Decimal = Field(default=Decimal("0.01"))

    @property
    def truth_path(self) -> Path:
        return self.truth_dir or (self.filestore_dir / "truth")


@lru_cache
def get_settings() -> Settings:
    return Settings()
