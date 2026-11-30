# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-08-24
### Added
- **Teacher-Student Architecture Alignment**: Added `FoundationVisionEncoder`, `GraphTransformer`, `TemporalTransformer`, and `CrossAttentionFusion` to `architectures.py`, resolving training-time teacher model import integrity.
- **Weight Distillation Protocol**: Created `scripts/export_weights.py` and `docs/ARCHITECTURE_DISTILLATION.md` for seamless teacher-to-student weight export with $\epsilon$-divergence validation.
- **Frozen Experiment Protocol**: Published `backend/experiments/experiment_protocol.json` locking seed (42), optimizer (AdamW), scheduler, and evaluation criteria for ablation experiments E1 through E4.
- **Automated Ablation Suite**: Introduced `scripts/run_ablation_suite.py` for reproducible E1–E4 ablation benchmarking and artifact generation.
- **Live Out-of-Distribution (OOD) Guard**: Integrated `OODDetector` directly into live `InferenceService.analyze_field` and `analyze_leaf` pipelines with automatic prediction withholding and telemetry reporting.
- **Deterministic Verification Suite**: Added `tests/test_deterministic_inference.py`, `tests/test_ood_detection.py`, and `tests/test_architecture_alignment.py`.
- **Skeleton Shimmer UI**: Created `Skeleton.tsx` loading placeholders and smooth CSS shimmer animations across Overview, Field Map, Leaf Scan, and History tabs.
- **Scientific Transparency**: Refactored spectral feature radar labels with explicit `(proxy)` descriptors and added explanatory disclaimers regarding learned embedding projections.
- **Comprehensive Reproduction Guide**: Published `REPRODUCE.md` detailing hardware specs, dataset acquisition, training commands, and benchmark results.

### Changed
- **Coverage Target**: Elevated code coverage enforcement floor to 85% in `pyproject.toml`.
- **Docker Hardening**: Pinned MinIO to `RELEASE.2024-07-04T14-25-45Z` and Nginx to `1.27.0-alpine`.
- **CI Workflow**: Added automated Ruff linting, test coverage reporting, and frontend build verification.
- **Temporal Progression Integrity**: Suppressed single-scan simulated progression output when temporal sequences are unavailable, adhering to the Real AI Policy.

### Fixed
- Fixed inline `__import__("sqlalchemy")` in `main.py` by introducing clean top-level imports.
- Fixed inline `import random` in `inference_service.py`.
- Fixed Celery Redis broker connection to read from `REDIS_URL` environment variable.
- Created missing `backend/app/workers/__init__.py` for proper package structure.

## [1.2.0] - 2026-05-02
### Added
- **Security Hardening**: Implemented Content-Security-Policy (CSP), Permissions-Policy, and HSTS headers.
- **Rate Limiting**: Added `slowapi` decorators to all analysis endpoints (10/min for field, 20/min for leaf).
- **Request Tracing**: Middleware to inject `X-Request-ID` into every request and log.
- **Image Guard**: Added `validate_image_dimensions` to reject images larger than 4096x4096px (pre-processing).
- **Concurrency Testing**: New backend test suite for simultaneous inference requests.
- **Frontend Error Boundary**: Graceful fallback UI for React component crashes.
- **Responsive Design**: Mobile and tablet breakpoints for the glassmorphic dashboard.
- **Architecture Diagram**: Mermaid-based visualization in the main README.

### Changed
- **Inference Lifecycle**: Moved `InferenceService` to `app.state` for better dependency injection and testability.
- **ML Hardening**: Restricted `torch.load` to `weights_only=True` for security.
- **Data Augmentation**: Added online Gaussian noise, scaling, and intensity shifts to synthetic and real training scripts.
- **Frontend Architecture**: Deduplicated `apiClient` into a shared service module.
- **Docker**: Converted frontend to a multi-stage Nginx build; switched to `npm ci` for deterministic installs.
- **Dependency Management**: Pinned all backend versions in `requirements.txt`.

### Fixed
- Duplicate static file mounts in `main.py`.
- Missing `useEffect` dependency warning in `App.jsx`.
- Undefined CSS classes (`dashboard-grid`, `btn-primary`).
- Mismatching props between `App.jsx` and tab components.

## [1.1.0] - 2026-04-28
### Added
- Real data training script (`train_real_data.py`) for PlantVillage dataset.
- Field-level canopy analysis with sliding window patch classifier.
- Async database persistence for scan history.

## [1.0.0] - 2026-04-28
### Added
- Initial release of the SST (Spatio-Spectral-Temporal) pipeline.
- Custom GraphSAGE, 1D-CNN, and BiLSTM architectures.
- Basic React dashboard.
