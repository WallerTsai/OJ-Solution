function resultingString(s: string): string {
    const st: string[] = [];
    for (const ch of s) {
        if (st.length > 0) {
            const d = Math.abs(st[st.length - 1].charCodeAt(0) - ch.charCodeAt(0));
            if (d === 1 || d === 25) {
                st.pop();
                continue;
            }
        }
        st.push(ch);
    }
    return st.join("");
};
