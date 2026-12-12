"""
AICTE CertiShield — Dataset Loader & In-Memory Relational Store
Loads and indexes the AICTE SIH26261 synthetic dataset.
"""

import os
import json
import csv
from typing import Dict, List, Optional, Any
from pathlib import Path

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data", "aicte_synthetic_dataset")

class AICTEDatasetStore:
    def __init__(self, data_dir: str = DATA_DIR):
        self.data_dir = data_dir
        self.applications: Dict[str, Dict[str, Any]] = {}
        self.applications_by_inst_id: Dict[str, Dict[str, Any]] = {}
        self.documents: Dict[str, Dict[str, Any]] = {}
        self.documents_by_app: Dict[str, List[Dict[str, Any]]] = {}
        self.ground_truth: Dict[str, Dict[str, Any]] = {}
        self.faculty_by_inst: Dict[str, List[Dict[str, Any]]] = {}
        self.infrastructure_by_inst: Dict[str, Dict[str, Any]] = {}
        self.verification_responses_by_doc: Dict[str, Dict[str, Any]] = {}
        self.cases: Dict[str, Dict[str, Any]] = {}
        self.audit_trail_by_case: Dict[str, List[Dict[str, Any]]] = {}
        self.is_loaded = False
        
        self.load_dataset()

    def load_dataset(self):
        if not os.path.exists(self.data_dir):
            print(f"[WARN] AICTE dataset directory not found at {self.data_dir}")
            return

        try:
            # 1. Applications
            app_file = os.path.join(self.data_dir, "applications", "applications.json")
            if os.path.exists(app_file):
                with open(app_file, "r", encoding="utf-8") as f:
                    apps = json.load(f)
                    for a in apps:
                        aid = a["application_id"]
                        iid = a["institution_id"]
                        self.applications[aid] = a
                        self.applications_by_inst_id[iid] = a

            # 2. Documents Manifest
            doc_file = os.path.join(self.data_dir, "documents", "documents_manifest.json")
            if os.path.exists(doc_file):
                with open(doc_file, "r", encoding="utf-8") as f:
                    docs = json.load(f)
                    for d in docs:
                        did = d["doc_id"]
                        aid = d["application_id"]
                        self.documents[did] = d
                        if aid not in self.documents_by_app:
                            self.documents_by_app[aid] = []
                        self.documents_by_app[aid].append(d)

            # 3. Ground Truth Labels
            gt_file = os.path.join(self.data_dir, "ground_truth_labels", "document_labels.json")
            if os.path.exists(gt_file):
                with open(gt_file, "r", encoding="utf-8") as f:
                    gts = json.load(f)
                    for g in gts:
                        self.ground_truth[g["doc_id"]] = g

            # 4. Faculty Records
            fac_file = os.path.join(self.data_dir, "faculty_records", "faculty.json")
            if os.path.exists(fac_file):
                with open(fac_file, "r", encoding="utf-8") as f:
                    facs = json.load(f)
                    for fac in facs:
                        iid = fac["institution_id"]
                        if iid not in self.faculty_by_inst:
                            self.faculty_by_inst[iid] = []
                        self.faculty_by_inst[iid].append(fac)

            # 5. Infrastructure Records
            infra_file = os.path.join(self.data_dir, "infrastructure", "infrastructure.json")
            if os.path.exists(infra_file):
                with open(infra_file, "r", encoding="utf-8") as f:
                    infras = json.load(f)
                    for inf in infras:
                        iid = inf["institution_id"]
                        self.infrastructure_by_inst[iid] = inf

            # 6. Verification Responses (Mock API)
            ver_file = os.path.join(self.data_dir, "verification_responses", "verification_responses.json")
            if os.path.exists(ver_file):
                with open(ver_file, "r", encoding="utf-8") as f:
                    vers = json.load(f)
                    for v in vers:
                        self.verification_responses_by_doc[v["doc_id"]] = v

            # 7. Case Management & Audit Trail
            case_file = os.path.join(self.data_dir, "case_management", "cases.json")
            if os.path.exists(case_file):
                with open(case_file, "r", encoding="utf-8") as f:
                    cases = json.load(f)
                    for c in cases:
                        self.cases[c["case_id"]] = c

            audit_file = os.path.join(self.data_dir, "case_management", "audit_trail.json")
            if os.path.exists(audit_file):
                with open(audit_file, "r", encoding="utf-8") as f:
                    auds = json.load(f)
                    for au in auds:
                        cid = au["case_id"]
                        if cid not in self.audit_trail_by_case:
                            self.audit_trail_by_case[cid] = []
                        self.audit_trail_by_case[cid].append(au)

            self.is_loaded = True
            print(f"[STORE] AICTE Dataset Store initialized: {len(self.applications)} apps, {len(self.documents)} docs, {len(self.cases)} cases.")
        except Exception as e:
            print(f"[ERROR] Failed to load dataset: {e}")

    def get_application(self, app_id_or_pid: str) -> Optional[Dict[str, Any]]:
        return self.applications.get(app_id_or_pid) or self.applications_by_inst_id.get(app_id_or_pid)

    def get_documents_for_app(self, app_id: str) -> List[Dict[str, Any]]:
        return self.documents_by_app.get(app_id, [])

    def get_infrastructure(self, inst_id: str) -> Optional[Dict[str, Any]]:
        return self.infrastructure_by_inst.get(inst_id)

    def get_faculty(self, inst_id: str) -> List[Dict[str, Any]]:
        return self.faculty_by_inst.get(inst_id, [])

    def get_verification_response(self, doc_id: str) -> Optional[Dict[str, Any]]:
        return self.verification_responses_by_doc.get(doc_id)

# Global singleton
dataset_store = AICTEDatasetStore()
