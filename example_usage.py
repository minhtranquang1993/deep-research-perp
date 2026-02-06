# -*- coding: utf-8 -*-
"""
Perplexity AI - Vi du su dung co ban
=====================================
Chay: python example_usage.py
"""

import sys
import io
import perplexity

# Fix encoding cho Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def main():
    # Tao client (khong can tai khoan)
    client = perplexity.Client()
    
    print("=" * 50)
    print("PERPLEXITY AI - Demo")
    print("=" * 50)
    
    # Nhap cau hoi tu nguoi dung
    query = input("\nNhap cau hoi cua ban: ")
    
    if not query.strip():
        query = "What is artificial intelligence?"
    
    print("\nDang tim kiem...\n")
    
    # Tim kiem voi Perplexity (them yeu cau tra loi tieng Viet)
    vietnamese_query = f"Tra loi bang tieng Viet: {query}"
    
    response = client.search(
        vietnamese_query,
        mode='auto',        # Che do: auto, pro, reasoning, deep research
        sources=['web'],    # Nguon: web, scholar, social
        language='vi-VN'    # Ngon ngu tieng Viet
    )
    
    # Hien thi ket qua
    if response and 'answer' in response:
        print("=" * 50)
        print("KET QUA:")
        print("=" * 50)
        print(response['answer'])
    else:
        print("Khong tim thay ket qua")

if __name__ == "__main__":
    main()
