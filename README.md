# 🔥 Fire Detection System

A computer vision-based fire detection system using classical image processing techniques with OpenCV.

## 🎯 Overview

This project detects potential fire threats in images by analyzing fire-like colors, spatial consistency, and area-based threat assessment. The system uses classical computer vision methods without deep learning, making it lightweight and explainable.

## ✨ Features

- **Color-based detection**: Identifies fire-like colors (orange, yellow, red) in HSV color space
- **Spatial analysis**: Groups neighboring pixels into meaningful regions
- **Area-based filtering**: Eliminates false alarms from small reflections or noise
- **Step-by-step visualization**: Saves intermediate processing steps for analysis
- **Batch processing**: Processes multiple images automatically

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- OpenCV
- NumPy

### Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/fire-detection-system.git
cd fire-detection-system
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your images to the `image_folder` directory (JPG format)

4. Run the detection:

```bash
python main.py
```

## 📁 Project Structure

```
fire-detection-system/
├── main.py                                    # Main detection script
├── requirements.txt                           # Python dependencies
├── README.md                                  # Project documentation
├── fire_detection_system_design_process_explanation.md  # Detailed technical explanation
└── image_folder/                              # Input images and results
    ├── input_image.jpg                        # Original images
    ├── input_image_step1_original.jpg         # Processing steps
    ├── input_image_step2_hsv.jpg
    ├── input_image_step3_mask.jpg
    ├── input_image_step4_morphology.jpg
    └── input_image_step5_result.jpg           # Final result
```

## 🔧 Configuration

You can adjust detection parameters in `main.py`:

- `MIN_FIRE_AREA`: Minimum pixel area to consider as fire threat (default: 150)
- `LOWER_FIRE` / `UPPER_FIRE`: HSV color range for fire detection
- `KERNEL`: Morphological operation kernel size

## 📊 How It Works

1. **Image Loading**: Reads all JPG images from input folder
2. **Color Space Conversion**: Converts BGR to HSV for better color detection
3. **Fire Color Masking**: Identifies fire-colored pixels using HSV thresholds
4. **Noise Reduction**: Applies morphological operations to clean the mask
5. **Region Detection**: Groups neighboring pixels into connected components
6. **Area Analysis**: Evaluates regions based on size to determine fire threat
7. **Visualization**: Draws bounding boxes and saves results

## 🎯 Key Principles

- **Neighborhood-based detection**: Fire is detected based on connected pixel regions, not individual pixels
- **Area threshold filtering**: Small regions are ignored to prevent false alarms
- **Explainable results**: All processing steps are saved for analysis

## 📈 Results

The system outputs:

- Console alerts for each processed image
- Step-by-step visualization images
- Final results with bounding boxes around detected fire regions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Ufuktan**

## 🔗 Technical Details

For detailed technical explanation of the detection process, see [fire_detection_system_design_process_explanation.md](fire_detection_system_design_process_explanation.md).
