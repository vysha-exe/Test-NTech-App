"""
Minimal Test Version of OpenBCI EEG Interface

This is a simplified version for testing without requiring all dependencies.
"""

import sys
import os
import time
import numpy as np
from typing import Optional, List

# Add src directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test if we can import the modules"""
    print("Testing imports...")
    
    try:
        # Test basic imports
        import numpy as np
        print("✓ NumPy imported successfully")
    except ImportError as e:
        print(f"✗ NumPy import failed: {e}")
        return False
    
    try:
        # Test our data acquisition module (without BrainFlow)
        from data_acquisition import get_available_ports
        print("✓ Data acquisition module imported successfully")
    except ImportError as e:
        print(f"✗ Data acquisition module import failed: {e}")
        return False
    
    try:
        # Test signal processing module
        from signal_processing.eeg_processor import EEGSignalProcessor
        print("✓ Signal processing module imported successfully")
    except ImportError as e:
        print(f"✗ Signal processing module import failed: {e}")
        return False
    
    return True

def test_signal_processing():
    """Test signal processing functionality"""
    print("\nTesting signal processing...")
    
    try:
        from signal_processing.eeg_processor import EEGSignalProcessor
        
        # Create test data
        sampling_rate = 250
        duration = 2  # seconds
        t = np.linspace(0, duration, sampling_rate * duration)
        
        # Generate test signal with multiple frequency components
        test_signal = (np.sin(2 * np.pi * 10 * t) +  # Alpha
                      0.5 * np.sin(2 * np.pi * 25 * t) +  # Beta
                      0.3 * np.sin(2 * np.pi * 60 * t) +  # Power line noise
                      0.1 * np.random.randn(len(t)))  # Noise
        
        # Reshape for multi-channel
        test_data = np.tile(test_signal, (4, 1))  # 4 channels
        
        # Create processor
        processor = EEGSignalProcessor(sampling_rate)
        
        # Test preprocessing
        processed_data = processor.apply_complete_preprocessing(test_data)
        
        # Test feature extraction
        features = processor.compute_spectral_features(processed_data)
        
        print(f"✓ Signal processing test completed")
        print(f"  - Input data shape: {test_data.shape}")
        print(f"  - Processed data shape: {processed_data.shape}")
        print(f"  - Extracted features: {list(features.keys())}")
        
        return True
        
    except Exception as e:
        print(f"✗ Signal processing test failed: {e}")
        return False

def test_data_acquisition():
    """Test data acquisition module"""
    print("\nTesting data acquisition module...")
    
    try:
        from data_acquisition import get_available_ports
        
        # Get available ports
        ports = get_available_ports()
        print(f"✓ Available COM ports: {ports}")
        
        # Test creating acquisition instance (without connecting)
        try:
            from data_acquisition import OpenBCIDataAcquisition
            print("✓ OpenBCIDataAcquisition class imported successfully")
            
            # Note: We can't test actual connection without BrainFlow installed
            print("  - Note: BrainFlow not installed, skipping connection test")
            
        except ImportError as e:
            print(f"  - BrainFlow import failed: {e}")
            print("  - This is expected if BrainFlow is not installed")
        
        return True
        
    except Exception as e:
        print(f"✗ Data acquisition test failed: {e}")
        return False

def test_gui_imports():
    """Test GUI imports (without running the GUI)"""
    print("\nTesting GUI imports...")
    
    try:
        # Test PyQt5 import
        try:
            from PyQt5.QtWidgets import QApplication
            print("✓ PyQt5 imported successfully")
        except ImportError:
            print("✗ PyQt5 not available - GUI will not work")
            return False
        
        # Test PyQtGraph import
        try:
            import pyqtgraph as pg
            print("✓ PyQtGraph imported successfully")
        except ImportError:
            print("✗ PyQtGraph not available - plotting will not work")
            return False
        
        # Test our GUI module
        try:
            from gui.main_window import OpenBCIMainWindow
            print("✓ GUI main window imported successfully")
        except ImportError as e:
            print(f"✗ GUI main window import failed: {e}")
            return False
        
        return True
        
    except Exception as e:
        print(f"✗ GUI import test failed: {e}")
        return False

def create_simple_test_app():
    """Create a simple test application without GUI"""
    print("\nCreating simple test application...")
    
    try:
        from signal_processing.eeg_processor import EEGSignalProcessor
        
        # Create a simple console-based test
        print("Simple EEG Signal Processing Test")
        print("=" * 40)
        
        # Generate test EEG data
        sampling_rate = 250
        duration = 5  # seconds
        t = np.linspace(0, duration, sampling_rate * duration)
        
        # Create realistic EEG-like signal
        eeg_signal = (
            2.0 * np.sin(2 * np.pi * 8 * t) +      # Alpha waves
            1.0 * np.sin(2 * np.pi * 20 * t) +     # Beta waves
            0.5 * np.sin(2 * np.pi * 60 * t) +     # Power line noise
            0.2 * np.random.randn(len(t))           # Random noise
        )
        
        # Create multi-channel data
        num_channels = 4
        eeg_data = np.tile(eeg_signal, (num_channels, 1))
        
        # Add some channel-specific variations
        for i in range(num_channels):
            eeg_data[i, :] += 0.1 * np.sin(2 * np.pi * (10 + i) * t)
        
        print(f"Generated test EEG data:")
        print(f"  - Channels: {num_channels}")
        print(f"  - Duration: {duration} seconds")
        print(f"  - Sampling rate: {sampling_rate} Hz")
        print(f"  - Data shape: {eeg_data.shape}")
        
        # Process the data
        processor = EEGSignalProcessor(sampling_rate)
        
        print("\nProcessing EEG data...")
        processed_data = processor.apply_complete_preprocessing(eeg_data)
        
        print("Extracting features...")
        features = processor.compute_spectral_features(processed_data)
        
        print("\nExtracted EEG band powers:")
        for band, power in features.items():
            if isinstance(power, np.ndarray):
                print(f"  - {band}: {power.mean():.2f} ± {power.std():.2f}")
        
        print("\n✓ Simple test application completed successfully!")
        return True
        
    except Exception as e:
        print(f"✗ Simple test application failed: {e}")
        return False

def main():
    """Main test function"""
    print("OpenBCI EEG Interface - Test Suite")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 5
    
    # Run tests
    if test_imports():
        tests_passed += 1
    
    if test_signal_processing():
        tests_passed += 1
    
    if test_data_acquisition():
        tests_passed += 1
    
    if test_gui_imports():
        tests_passed += 1
    
    if create_simple_test_app():
        tests_passed += 1
    
    # Summary
    print("\n" + "=" * 50)
    print(f"Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The application is ready to use.")
        print("\nNext steps:")
        print("1. Install missing dependencies if needed:")
        print("   pip install brainflow PyQt5 pyqtgraph")
        print("2. Connect your OpenBCI hardware")
        print("3. Run the full application: python src/main.py")
    else:
        print("⚠️  Some tests failed. Check the error messages above.")
        print("\nTo install missing dependencies:")
        print("pip install brainflow PyQt5 pyqtgraph numpy scipy matplotlib pandas pyserial")
    
    return tests_passed == total_tests

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
