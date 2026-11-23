class ProductOfNumbers {
    private preProd: number[];

    constructor() {
        this.preProd = [1];
    }

    add(num: number): void {
        if (num !== 0) {
            this.preProd.push(this.preProd[this.preProd.length - 1] * num);
        } else {
            this.preProd = [1];
        }
    }

    getProduct(k: number): number {
        const len = this.preProd.length;
        if (len <= k) return 0;
        return this.preProd[len - 1] / this.preProd[len - 1 - k];
    }
}