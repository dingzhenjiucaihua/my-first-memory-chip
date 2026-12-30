`default_nettype none

module tt_um_dingzhenjiucaihua_mem (
    input  wire [7:0] ui_in,    // [0]=写使能we, [3:1]=3位Bank地址(0~7), [7:4]=低4位写入数据
    output wire [7:0] uo_out,   // 8位并行读出数据总线 (Data Out [7:0])
    input  wire [7:0] uio_in,   // [7:4]=高4位写入数据（与ui_in[7:4]拼成完整8-bit并行总线）
    output wire [7:0] uio_out,  // 未使用
    output wire [7:0] uio_oe,   // 配置为全输入模式 (0)
    input  wire       ena,      // 芯片总使能
    input  wire       clk,      // 系统主时钟
    input  wire       rst_n     // 低电平有效复位
);

    // 1. 解析 HBM 通道控制信号与 8-bit 并行数据总线
    wire       we       = ui_in[0];                  // 写使能
    wire [2:0] addr     = ui_in[3:1];                // 3-bit 地址线（寻址 8 个 Bank）
    wire [7:0] data_in  = {uio_in[7:4], ui_in[7:4]}; // 拼接成完整 8-bit 并行写入总线

    // 2. 定义 64-bit 并行存储阵列（8 个 Bank × 8-bit/Bank = 64 个物理触发器）
    reg [7:0] hbm_mem_array [0:7];
    integer i;

    // 3. 同步并行写入与复位逻辑
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            // 复位时同步清空全部 64-bit 存储单元
            for (i = 0; i < 8; i = i + 1) begin
                hbm_mem_array[i] <= 8'h00;
            end
        end else if (ena && we) begin
            // 写使能有效时，向指定 Bank 地址的 8-bit 存储单元同时并发写入数据
            hbm_mem_array[addr] <= data_in;
        end
    end

    // 4. 并行高速读出：通过多路选择器实时输出选中 Bank 的 8-bit 数据
    assign uo_out  = hbm_mem_array[addr];
    assign uio_out = 8'b00000000;
    assign uio_oe  = 8'b00000000; // 双向引脚全部配置为输入模式

    // 防止未使用的 uio_in 低 4 位在晶圆厂综合时产生悬空警告
    wire _unused = &{uio_in[3:0], 1'b0};

endmodule
