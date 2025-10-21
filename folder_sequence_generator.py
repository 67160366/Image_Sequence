import os
import cv2
import numpy as np
from pathlib import Path
import json
from typing import Dict, List, Tuple
import argparse

class FolderSequenceGenerator:
    """
    สร้าง Image Sequence จากแต่ละโฟลเดอร์ใน dataset
    แต่ละโฟลเดอร์จะกลายเป็น Image Sequence แยกกัน
    """
    
    def __init__(self, dataset_path: str, output_path: str = "folder_sequences"):
        self.dataset_path = Path(dataset_path)
        self.output_path = Path(output_path)
        
        # สร้างโฟลเดอร์ output
        self.output_path.mkdir(exist_ok=True)
    
    def get_folder_sequences(self) -> Dict[str, List[str]]:
        """
        รวบรวมภาพจากแต่ละโฟลเดอร์และเรียงลำดับ
        Returns: Dict[folder_name, List[image_paths]]
        """
        sequences = {}
        
        # ตรวจสอบโฟลเดอร์ Found
        found_path = self.dataset_path / "Found"
        if found_path.exists():
            for folder in found_path.iterdir():
                if folder.is_dir():
                    folder_name = folder.name
                    image_files = list(folder.glob("*.png"))
                    image_files.sort()  # เรียงลำดับตามชื่อไฟล์
                    sequences[folder_name] = [str(img) for img in image_files]
        
        # ตรวจสอบโฟลเดอร์ NotFound
        notfound_path = self.dataset_path / "NotFound"
        if notfound_path.exists():
            # รวบรวมภาพทั้งหมดใน NotFound
            image_files = list(notfound_path.glob("*.png"))
            image_files.sort()  # เรียงลำดับตามชื่อไฟล์
            sequences["NotFound"] = [str(img) for img in image_files]
        
        return sequences
    
    def create_sequence_video(self, image_paths: List[str], output_file: str, fps: int = 10):
        """
        สร้างวิดีโอจาก sequence ของภาพ
        """
        if not image_paths:
            return False
            
        # อ่านภาพแรกเพื่อหาขนาด
        first_image = cv2.imread(image_paths[0])
        if first_image is None:
            print(f"Error: Cannot read image {image_paths[0]}")
            return False
            
        height, width, layers = first_image.shape
        
        # ตั้งค่า video writer
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        video_writer = cv2.VideoWriter(output_file, fourcc, fps, (width, height))
        
        # เขียนภาพแต่ละเฟรม
        for img_path in image_paths:
            img = cv2.imread(img_path)
            if img is not None:
                video_writer.write(img)
            else:
                print(f"Warning: Cannot read image {img_path}")
        
        video_writer.release()
        return True
    
    def create_sequence_gif(self, image_paths: List[str], output_file: str, duration: int = 100):
        """
        สร้าง GIF จาก sequence ของภาพ
        """
        try:
            from PIL import Image
            
            images = []
            for img_path in image_paths:
                img = Image.open(img_path)
                images.append(img)
            
            if images:
                images[0].save(
                    output_file,
                    save_all=True,
                    append_images=images[1:],
                    duration=duration,
                    loop=0
                )
                return True
        except ImportError:
            print("PIL (Pillow) not installed. Cannot create GIF.")
        except Exception as e:
            print(f"Error creating GIF: {e}")
        
        return False
    
    def generate_all_sequences(self, output_format: str = 'both', fps: int = 10, gif_duration: int = 100):
        """
        สร้าง sequence ทั้งหมดสำหรับทุกโฟลเดอร์
        """
        sequences = self.get_folder_sequences()
        results = {}
        
        print(f"Found {len(sequences)} folders to process:")
        for folder_name, image_paths in sequences.items():
            print(f"  {folder_name}: {len(image_paths)} images")
        
        for folder_name, image_paths in sequences.items():
            folder_output_dir = self.output_path / folder_name
            folder_output_dir.mkdir(exist_ok=True)
            
            results[folder_name] = []
            
            print(f"\nProcessing folder '{folder_name}': {len(image_paths)} images")
            
            # สร้างวิดีโอ
            if output_format in ['video', 'both']:
                video_file = folder_output_dir / f"{folder_name}_sequence.mp4"
                if self.create_sequence_video(image_paths, str(video_file), fps):
                    results[folder_name].append({
                        'type': 'video',
                        'file': str(video_file),
                        'frames': len(image_paths)
                    })
                    print(f"  Created video: {video_file}")
            
            # สร้าง GIF
            if output_format in ['gif', 'both']:
                gif_file = folder_output_dir / f"{folder_name}_sequence.gif"
                if self.create_sequence_gif(image_paths, str(gif_file), gif_duration):
                    results[folder_name].append({
                        'type': 'gif', 
                        'file': str(gif_file),
                        'frames': len(image_paths)
                    })
                    print(f"  Created GIF: {gif_file}")
        
        # บันทึกผลลัพธ์
        results_file = self.output_path / "generation_results.json"
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\nResults saved to: {results_file}")
        return results
    
    def print_statistics(self):
        """
        แสดงสถิติของ dataset
        """
        sequences = self.get_folder_sequences()
        
        print("=== Dataset Statistics ===")
        total_images = 0
        
        for folder_name, image_paths in sequences.items():
            img_count = len(image_paths)
            print(f"{folder_name}: {img_count} images")
            total_images += img_count
        
        print(f"\nTotal: {len(sequences)} folders, {total_images} images")


def main():
    parser = argparse.ArgumentParser(description='Generate Image Sequences from Each Folder in Dataset')
    parser.add_argument('--dataset', '-d', default='Dataset/Dataset', 
                       help='Path to dataset directory')
    parser.add_argument('--output', '-o', default='folder_sequences',
                       help='Output directory for generated sequences')
    parser.add_argument('--format', '-f', choices=['video', 'gif', 'both'], default='both',
                       help='Output format: video, gif, or both')
    parser.add_argument('--fps', type=int, default=10,
                       help='Frames per second for video output')
    parser.add_argument('--gif-duration', type=int, default=100,
                       help='Duration per frame in GIF (milliseconds)')
    parser.add_argument('--stats-only', action='store_true',
                       help='Show only statistics without generating sequences')
    
    args = parser.parse_args()
    
    # ตรวจสอบว่า dataset path มีอยู่
    if not os.path.exists(args.dataset):
        print(f"Error: Dataset path '{args.dataset}' not found")
        return
    
    # สร้าง generator
    generator = FolderSequenceGenerator(args.dataset, args.output)
    
    # แสดงสถิติ
    generator.print_statistics()
    
    # สร้าง sequences (ถ้าไม่ใช่ stats-only)
    if not args.stats_only:
        print(f"\nGenerating sequences in '{args.output}' directory...")
        generator.generate_all_sequences(
            output_format=args.format,
            fps=args.fps,
            gif_duration=args.gif_duration
        )
        print("\nDone!")


if __name__ == "__main__":
    main()

