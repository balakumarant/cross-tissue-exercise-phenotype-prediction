"""
Master End-to-End Orchestrator for Stage 8 Full Model Completion & Validation
Executes the complete analytic pipeline and updates execution_manifest.json.
"""

import sys
import os
import time
import subprocess
import json
from datetime import datetime

PIPELINE_STEPS = [
    {
        'id': '02_preprocessing',
        'name': 'Leakage-Free Preprocessing Audit',
        'script': 'stage8_full_model_completion/02_preprocessing/preprocessing_validation.py',
        'expected_outputs': [
            'stage8_full_model_completion/02_preprocessing/leakage_validation_report.md'
        ]
    },
    {
        'id': '03_primary_model',
        'name': 'Primary Model Reproduction & Benchmarking',
        'script': 'stage8_full_model_completion/03_primary_model/final_primary_model.py',
        'expected_outputs': [
            'stage8_full_model_completion/03_primary_model/primary_model_metrics.csv',
            'stage8_full_model_completion/03_primary_model/primary_model_fold_predictions.csv'
        ]
    },
    {
        'id': '04_transcriptomic_models',
        'name': 'Multi-Tissue Transcriptomic Model Suite',
        'script': 'stage8_full_model_completion/04_transcriptomic_models/run_tx_comparison.py',
        'expected_outputs': [
            'stage8_full_model_completion/04_transcriptomic_models/transcriptomic_model_comparison.csv'
        ]
    },
    {
        'id': '05_robustness',
        'name': 'Comprehensive Robustness and Sensitivity Suite',
        'script': 'stage8_full_model_completion/05_robustness/robustness_analysis.py',
        'expected_outputs': [
            'stage8_full_model_completion/05_robustness/robustness_results.csv'
        ]
    },
    {
        'id': '06_individual_predictions',
        'name': 'Individual Animal Prediction and Error Analysis',
        'script': 'stage8_full_model_completion/06_individual_predictions/generate_individual_predictions.py',
        'expected_outputs': [
            'stage8_full_model_completion/06_individual_predictions/individual_animal_predictions.csv'
        ]
    },
    {
        'id': '07_uncertainty_calibration',
        'name': 'Uncertainty Calibration and Prediction Intervals',
        'script': 'stage8_full_model_completion/07_uncertainty_calibration/run_calibration_analysis.py',
        'expected_outputs': [
            'stage8_full_model_completion/07_uncertainty_calibration/calibration_analysis.csv'
        ]
    },
    {
        'id': '08_statistical_validation',
        'name': 'Formal Hypothesis Testing and Statistical Comparisons',
        'script': 'stage8_full_model_completion/08_statistical_validation/run_model_comparisons.py',
        'expected_outputs': [
            'stage8_full_model_completion/08_statistical_validation/model_comparison_tests.csv'
        ]
    },
    {
        'id': '10_architecture_render',
        'name': 'System Architecture Diagram Generation',
        'script': 'stage8_full_model_completion/10_reproducibility/render_architecture_diagram.py',
        'expected_outputs': [
            'stage8_full_model_completion/10_reproducibility/final_model_architecture.png'
        ]
    }
]

def main():
    print("=" * 70)
    print("STAGE 8 MASTER REPRODUCIBILITY ORCHESTRATION PIPELINE")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print("=" * 70)
    
    manifest = {
        'pipeline_title': 'MoTrPAC Exercise Adaptation Stage 8 Full Model Completion',
        'execution_start': datetime.now().isoformat(),
        'python_version': sys.version,
        'steps': [],
        'overall_status': 'IN_PROGRESS'
    }
    
    total_start = time.time()
    all_success = True
    
    for step in PIPELINE_STEPS:
        print(f"\n[STEP {step['id']}] Executing: {step['name']}...")
        script_path = step['script']
        t0 = time.time()
        
        step_rec = {
            'step_id': step['id'],
            'step_name': step['name'],
            'script': script_path,
            'start_time': datetime.now().isoformat()
        }
        
        try:
            res = subprocess.run([sys.executable, script_path], capture_output=True, text=True, check=True)
            elapsed = time.time() - t0
            print(f"  --> COMPLETED in {elapsed:.2f}s")
            
            # Verify outputs
            missing = [f for f in step['expected_outputs'] if not os.path.exists(f)]
            if missing:
                print(f"  [WARNING] Missing expected outputs: {missing}")
                step_rec['status'] = 'WARNING_OUTPUTS_MISSING'
                step_rec['missing_files'] = missing
                all_success = False
            else:
                print(f"  [PASS] All {len(step['expected_outputs'])} expected artifact(s) verified.")
                step_rec['status'] = 'SUCCESS'
                step_rec['outputs'] = step['expected_outputs']
                
            step_rec['elapsed_seconds'] = elapsed
            step_rec['stdout_tail'] = res.stdout[-300:] if res.stdout else ''
            
        except subprocess.CalledProcessError as e:
            elapsed = time.time() - t0
            print(f"  [ERROR] Execution failed with exit code {e.returncode}")
            print(f"  Stderr: {e.stderr[-400:]}")
            step_rec['status'] = 'FAILED'
            step_rec['exit_code'] = e.returncode
            step_rec['stderr'] = e.stderr
            all_success = False
            
        manifest['steps'].append(step_rec)
        
    total_elapsed = time.time() - total_start
    manifest['execution_end'] = datetime.now().isoformat()
    manifest['total_elapsed_seconds'] = total_elapsed
    manifest['overall_status'] = 'SUCCESS' if all_success else 'FAILED'
    
    manifest_path = "stage8_full_model_completion/10_reproducibility/execution_manifest.json"
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=2)
        
    print("\n" + "=" * 70)
    print(f"PIPELINE COMPLETED: Overall Status = {manifest['overall_status']}")
    print(f"Total Elapsed Time: {total_elapsed:.2f} seconds")
    print(f"Execution Manifest saved to: {manifest_path}")
    print("=" * 70)

if __name__ == '__main__':
    main()
